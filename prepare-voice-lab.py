import pathlib, tempfile, urllib.request, zipfile, tarfile, shutil
root=pathlib.Path(__file__).resolve().parent
out=root/'voice-assets'
out.mkdir(exist_ok=True)
model='vosk-model-small-kz-0.42'
with tempfile.TemporaryDirectory() as tmp:
    p=pathlib.Path(tmp)
    urllib.request.urlretrieve('https://alphacephei.com/vosk/models/'+model+'.zip',p/'model.zip')
    with zipfile.ZipFile(p/'model.zip') as z, tarfile.open(out/'kazakh.tar.gz','w:gz') as t:
        for item in z.infolist():
            name=pathlib.PurePosixPath(item.filename)
            if name.is_absolute() or '..' in name.parts or not name.parts or name.parts[0]!=model:
                raise ValueError('Unexpected model path')
            if item.is_dir(): continue
            info=tarfile.TarInfo(str(name))
            info.size=item.file_size
            with z.open(item) as f: t.addfile(info,f)
urllib.request.urlretrieve('https://cdn.jsdelivr.net/npm/vosk-browser@0.0.8/dist/vosk.js',out/'vosk.js')
print('Voice assets prepared')
