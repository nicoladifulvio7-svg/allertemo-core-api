from __future__ import annotations
import torch
import torch.nn as nn


class RiskNet(nn.Module):
    """
    Mini-rete neurale (prima versione) per stimare un rischio 0..1
    Input: [wind, soil_moisture, rain, traffic]
    Output: risk (0..1)
    """
    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
            nn.Sigmoid(),
        )

    @torch.inference_mode()
    def predict(self, wind: float, soil_moisture: float, rain: float, traffic: float) -> float:
        x = torch.tensor([[wind, soil_moisture, rain, traffic]], dtype=torch.float32)
        y = self.net(x).item()
        return float(y)


MODEL = RiskNet()
MODEL.eval()


def predict_risk(wind: float, soil_moisture: float, rain: float, traffic: float) -> dict:
    risk = MODEL.predict(wind, soil_moisture, rain, traffic)

    if risk >= 0.85:
        level = "ROSSO"
        msg = "ALLERTA ALTA: attivare protocollo maxi-emergenza"
    elif risk >= 0.60:
        level = "ARANCIONE"
        msg = "ALLERTA MEDIA: aumentare monitoraggio e risorse"
    elif risk >= 0.35:
        level = "GIALLO"
        msg = "ATTENZIONE: rischio moderato"
    else:
        level = "VERDE"
        msg = "Rischio basso"

    return {"risk": risk, "level": level, "message": msg}