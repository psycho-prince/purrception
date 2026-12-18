from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import io, json
import numpy as np
import soundfile as sf
from scipy.signal import find_peaks

app = FastAPI(title="Purrception API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
MAX_BYTES = 12 * 1024 * 1024

@app.get("/health")
def health():
    return {"status": "ok", "product": "Purrception", "analysis": "experimental acoustic features"}

def estimate_pitch(frame, sr):
    frame = frame - np.mean(frame)
    if len(frame) < 128 or np.max(np.abs(frame)) < 1e-5: return None
    corr = np.correlate(frame, frame, mode="full")[len(frame)-1:]
    lo, hi = max(1, int(sr/1000)), min(len(corr)-1, int(sr/60))
    if hi <= lo: return None
    peaks, _ = find_peaks(corr[lo:hi])
    if not len(peaks): return None
    lag = int(peaks[np.argmax(corr[lo:hi][peaks])] + lo)
    return float(sr/lag) if lag else None

@app.post("/analyze")
async def analyze(audio: UploadFile = File(...), context: str = Form("{}")):
    raw = await audio.read()
    if not raw or len(raw) > MAX_BYTES: raise HTTPException(400, "Audio is empty or exceeds the 12 MB limit.")
    try:
        ctx = json.loads(context or "{}")
        signal, sr = sf.read(io.BytesIO(raw), dtype="float32", always_2d=False)
    except Exception:
        raise HTTPException(415, "Could not read audio. Please record or export WAV.")
    if signal.ndim > 1: signal = signal.mean(axis=1)
    if len(signal) < int(sr*.25): raise HTTPException(400, "Record at least 0.25 seconds.")
    if sr < 8000: raise HTTPException(400, "Audio sample rate is too low.")
    signal = np.nan_to_num(signal)
    duration = len(signal)/sr
    rms, peak = float(np.sqrt(np.mean(signal**2))), float(np.max(np.abs(signal)))
    frame_len = max(256, int(sr*.04))
    pitches, centroids, energies = [], [], []
    for start in range(0, len(signal)-frame_len, frame_len):
        frame = signal[start:start+frame_len]
        energy = float(np.sqrt(np.mean(frame**2))); energies.append(energy)
        if energy > max(.004, rms*.25):
            pitch = estimate_pitch(frame, sr)
            if pitch and 60 <= pitch <= 1200: pitches.append(pitch)
            spec = np.abs(np.fft.rfft(frame*np.hanning(len(frame))))
            freqs = np.fft.rfftfreq(len(frame), 1/sr)
            if spec.sum() > 0: centroids.append(float((freqs*spec).sum()/spec.sum()))
    pitch = float(np.median(pitches)) if pitches else None
    centroid = float(np.median(centroids)) if centroids else None
    variation = float(np.std(energies)) if energies else 0.0
    observations = [f"Voiced portions have an estimated median pitch near {round(pitch)} Hz." if pitch else "A stable pitch could not be estimated."]
    observations.append("The recording is relatively quiet." if rms < .015 else "The recording has relatively high average amplitude." if rms > .12 else "The recording has moderate average amplitude.")
    if centroid: observations.append(f"Median spectral brightness estimate: {round(centroid)} Hz.")
    if variation > .035: observations.append("Loudness varies noticeably during the clip.")
    situation = str(ctx.get("situation", "Not specified"))
    body = str(ctx.get("body_language", "Not specified"))
    change = str(ctx.get("recent_change", "No change reported"))
    possibilities = []
    mapping = {
        "Near food or feeding time": "Food anticipation or a request for food may be one possibility.",
        "Greeting or reunion": "Social greeting or attention-seeking may be one possibility.",
        "During play": "Play-related excitement or an attempt to engage may be one possibility.",
        "Being touched or handled": "The cat may be responding to touch; comfort depends on its full body language.",
        "Alone or seeking attention": "Contact-seeking or attention-seeking may be one possibility.",
        "Unfamiliar place or situation": "Uncertainty or stress may be possible; watch for hiding or attempts to leave."
    }
    if situation in mapping: possibilities.append(mapping[situation])
    body_map = {
        "Relaxed posture, soft eyes": "Relaxed posture can be consistent with comfort.",
        "Ears back, crouched or hiding": "These cues can indicate discomfort, fear or stress.",
        "Tail lashing, tense body": "A tense body or lashing tail can indicate irritation or overstimulation.",
        "Rubbing, tail upright": "Rubbing and an upright tail can occur during friendly social contact.",
        "Open-mouth breathing or obvious distress": "This can be urgent. Contact a veterinarian promptly, especially if breathing is difficult."
    }
    if body in body_map: possibilities.append(body_map[body])
    if change == "Yes, this is new or unusual": possibilities.append("Because this behaviour is new, monitor closely and consider veterinary advice.")
    if not possibilities: possibilities.append("There is not enough context to suggest a likely situation. Add observations about what happened before and after the sound.")
    return {"status":"experimental","duration_seconds":round(duration,2),"features":{"median_pitch_hz":round(pitch,1) if pitch else None,"average_amplitude_rms":round(rms,4),"peak_amplitude":round(peak,4),"spectral_brightness_hz":round(centroid,1) if centroid else None,"loudness_variation":round(variation,4)},"observations":observations,"possible_interpretations":possibilities,"context_used":{"situation":situation,"body_language":body,"recent_change":change},"disclaimer":"Not a translation or diagnosis. Audio features and context provide cautious possibilities only."}
