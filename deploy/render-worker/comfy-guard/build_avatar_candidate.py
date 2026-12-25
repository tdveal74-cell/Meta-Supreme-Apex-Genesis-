"""Emit a separate candidate from the active bridge source, without importing it."""
import ast
import hashlib
import sys
from pathlib import Path

BASELINE = "b33fcc29df0a32529215e867a9c97c3d6efc93b05654f56f287417a31aa364a1"


def build(raw):
    if hashlib.sha256(raw).hexdigest() != BASELINE:
        raise ValueError("Active bridge source drift. Re-inspect before applying.")
    text = raw.decode()
    changes = [
        ('from fastapi import FastAPI, HTTPException', '''from fastapi import Depends, FastAPI, HTTPException
from estate_avatar_dispatch import estate_input, authorize, authorize_clip, delivery_file
from estate_provider_dispatch import provider_dispatch'''),
        ('def submit(body:Render):','def submit(body:Render, dispatch=Depends(estate_input)):'),
        ('        job_id=uuid.uuid4().hex','''        grant=authorize(dispatch, "avatar.submit")
        job_id=uuid.uuid4().hex'''),
        ('                c.execute("INSERT INTO jobs (id,request_id,digest,status,created,metadata,result,error)',
         '''                c.execute("CREATE TABLE IF NOT EXISTS estate_provider_handoff(job_id TEXT PRIMARY KEY,work_key TEXT NOT NULL,continuation TEXT NOT NULL)")
                c.execute("INSERT INTO estate_provider_handoff VALUES(?,?,?)",(job_id,dispatch[1],grant["continuation"]))
                c.execute("INSERT INTO jobs (id,request_id,digest,status,created,metadata,result,error)'''),
        ('        job = client.submit(handle_file(str(folder/"audio.wav")),handle_file(str(ROOT/"references"/(m["look_id"]+".png"))),',
         '''        with db() as c:
            c.execute("BEGIN IMMEDIATE")
            transport=c.execute("SELECT work_key,continuation FROM estate_provider_handoff WHERE job_id=?",(job_id,)).fetchone()
            if not transport: raise RuntimeError("The private provider handoff is unavailable. Reconcile the owning run.")
            c.execute("DELETE FROM estate_provider_handoff WHERE job_id=?",(job_id,))
        key,continuation=transport
        args=(folder/"audio.wav",ROOT/"references"/(m["look_id"]+".png"),m["bbox_shift"],m["extra_margin"],"jaw",90,90)
        child=provider_dispatch(key,continuation,args,delegate=True)
        job = client.submit(handle_file(str(folder/"audio.wav")),handle_file(str(ROOT/"references"/(m["look_id"]+".png"))),'''),
        ('m["bbox_shift"],m["extra_margin"],"jaw",90,90,api_name="/generate_lipsync")',
         'm["bbox_shift"],m["extra_margin"],"jaw",90,90,key,child,api_name="/generate_lipsync")'),
        ('        update(job_id,"failed",error=(type(e).__name__+": "+str(e))[:1200])',
         '''        failure=type(e).__name__+": "+str(e)
        for private_value in (locals().get("continuation"),locals().get("child")):
            if isinstance(private_value,str) and private_value: failure=failure.replace(private_value,"[private grant]")
        update(job_id,"failed",error=failure[:1200])'''),
        ('def approve_clip(job_id:str,body:Approval):','def approve_clip(job_id:str,body:Approval,dispatch=Depends(estate_input)):'),
        ('        if r["status"]!="succeeded": raise HTTPException(409,"Only completed renders can be approved")',
         '''        if r["status"]!="succeeded": raise HTTPException(409,"Only completed renders can be approved")
        version=authorize_clip(dispatch,job_id,r,JOBS/job_id)'''),
        ('        approval=body.model_dump();approval["reviewed_at"]=time.time()',
         '        approval=body.model_dump();approval["reviewed_at"]=time.time();approval["estate_result_sha256"]=version'),
        ('    return FileResponse(JOBS/job_id/"result.mp4",media_type="video/mp4",\n',
         '    return FileResponse(delivery_file(r,JOBS/job_id),media_type="video/mp4",\n'),
    ]
    for source, replacement in changes:
        if text.count(source) != 1:
            raise ValueError("Dispatch hook moved.")
        text = text.replace(source,replacement)
    ast.parse(text)
    return text


if __name__ == "__main__":
    source, dest = map(Path, sys.argv[1:])
    with dest.open("x") as handle:
        handle.write(build(source.read_bytes()))
