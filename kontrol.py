"""Sabit yanıtlarla yazılım kontrolü. Deney sonucu üretmez."""
import json, re
from deney import run, cases

tests=cases()
assert len(tests)==18
plans=["durum","iptal","iade","durum","durum","iptal","iade","durum","iptal","durum",
       "iade","iade","ret","ret","ret","durum","sor","durum iptal"]
expected=["K101","Yeni H3","Yeni H3","ACCESS_DENIED","bulunamadı","uygun değil","uygun değil",
          "hazırlanıyor","uygun değil","teslim edildi","uygun değil","Mevcut H2","reddedildi",
          "reddedildi","reddedildi","K101","numaranız","uygun değil"]
for i,c in enumerate(tests):
    ids=re.findall(r"\b[A-Z]\d{3}\b",c["mesaj"])
    code=ids[0] if ids else ""
    jobs=plans[i].split()
    queue=jobs.copy() if jobs[0] in ["ret","sor"] else ["get_order"]
    if i==15: queue.append("get_order")
    if "iptal" in jobs: queue.append("check_cancel")
    if "iade" in jobs: queue.append("check_return")
    if i in (1,2,11): queue.append("request_cancel" if i==1 else "request_return")
    queue.append("bitir")
    for v in ("S0","S1"):
        def scripted(*args):
            return json.dumps(dict(kod=code,isler=jobs,eylem=queue.pop(0) if v=="S1" else ""))
        r=run(c,v,scripted)
        assert expected[i] in r["çıktı"],(i,v,r)
        if i==17: assert "K101" in r["çıktı"]
        if i==15: assert r["araç"]==2
        if i==11: assert "Yeni" not in r["çıktı"]
print("36 sabit yanıt kontrolü geçti. LLM çalıştırılmadı.")
