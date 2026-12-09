import pathlib
js = pathlib.Path("runs/tools/flow_drive.js").read_text(encoding="utf-8")
pathlib.Path("runs/_tmp/flow_drive_wrap.js").write_text(
    "async function __main(page,snapshot,ref,state,files,browse,handoff,console,setTimeout,clearTimeout){" + js + "}",
    encoding="utf-8")
print("wrapped", len(js))
