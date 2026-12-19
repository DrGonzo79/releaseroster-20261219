import json
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="ReleaseRoster API", version="0.1.0")
DATA = json.loads((Path(__file__).parents[1] / "data" / "demo.json").read_text())


class ReleaseCheck(BaseModel):
    subject_name: str = Field(min_length=2, max_length=120)
    subject_email: EmailStr
    commercial_consent: bool
    ai_consent: Literal["allowed", "declined", "not_asked"]
    template_version: str = Field(pattern=r"^2026\.\d+$")
    signature_hash: str = Field(min_length=16, max_length=128)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/events/{event_id}/roster")
def roster(event_id: str) -> dict:
    if event_id != DATA["event"]["id"]:
        raise HTTPException(status_code=404, detail="Event not found")
    signers = DATA["signers"]
    signed = sum(item["status"] == "signed" for item in signers)
    return {"event": DATA["event"], "signers": signers, "summary": {"signed": signed, "total": len(signers), "completion": round(signed / len(signers), 2)}}


@app.post("/releases/validate")
def validate_release(release: ReleaseCheck) -> dict:
    gaps: list[str] = []
    if not release.commercial_consent:
        gaps.append("commercial_consent")
    if release.ai_consent == "not_asked":
        gaps.append("ai_consent_choice")
    return {"valid": not gaps, "gaps": gaps, "template_version": release.template_version, "evidence_id": f"rr-{release.signature_hash[:12]}"}
