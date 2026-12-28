"""Build from the known on-host Space mirror. Publication needs matching upstream source."""
import ast
import hashlib
import sys
from pathlib import Path

MIRROR = "86c6e40e11f332f15e24d84b1b8301c6b88d5a5d1a869f3b7cd3c1de6af94fbb"

def build(raw):
    if hashlib.sha256(raw).hexdigest() != MIRROR:
        raise ValueError("Space mirror drift. Check the current private upstream revision.")
    s = raw.decode()
    edits = [
        ('import spaces','import spaces\nfrom estate_provider_dispatch import run_with_grant, ProviderHold'),
        ('def generate(audio_path: str, video_path: str,','def _generate_gpu(audio_path: str, video_path: str,'),
        ('def health() -> dict:', '''def generate(audio_path, video_path, bbox_shift=0, extra_margin=10, parsing_mode="jaw",
             left_cheek_width=90, right_cheek_width=90, estate_key="", estate_ticket=""):
    args=(audio_path, video_path, bbox_shift, extra_margin, parsing_mode, left_cheek_width, right_cheek_width)
    try:
        return run_with_grant(estate_key,estate_ticket,args,_generate_gpu)
    except ProviderHold as exc:
        raise gr.Error(str(exc)) from exc


def health() -> dict:'''),
        ('audio=gr.Audio(label="Approved voice audio",type="filepath")',
         'audio=gr.File(label="Approved voice audio",file_types=["audio"],type="filepath")'),
        ('            run=gr.Button("Generate presenter pilot")','''            estate_key=gr.Textbox(label="Dispatch work",visible=False)
            estate_ticket=gr.Textbox(label="Private dispatch grant",type="password",visible=False)
            run=gr.Button("Generate presenter pilot")'''),
        ('run.click(generate,inputs=[audio,reference,shift,margin,mode,left,right],',
         'run.click(generate,inputs=[audio,reference,shift,margin,mode,left,right,estate_key,estate_ticket],'),
    ]
    for a,b in edits:
        if s.count(a)!=1:
            raise ValueError("The private Space entry point changed.")
        s=s.replace(a,b)
    tree=ast.parse(s)
    consumers=[n for n in ast.walk(tree) if isinstance(n,ast.Name) and n.id=="_generate_gpu" and isinstance(n.ctx,ast.Load)]
    if len(consumers)!=1:
        raise ValueError("Unexpected additional GPU invocation path.")
    return s

if __name__=="__main__":
    source,dest=map(Path,sys.argv[1:])
    with dest.open("x") as handle:
        handle.write(build(source.read_bytes()))
