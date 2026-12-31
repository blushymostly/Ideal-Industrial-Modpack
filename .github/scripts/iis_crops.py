"""Remove the unconditional optional Tinkers' Construct callback in the pinned IIS build."""
import hashlib
import io
import zipfile


def adapt(data):
    if hashlib.sha256(data).hexdigest() != "e5d172483f12f002031e565912dd66949cb837763ae87b06373fdeab79af70b0":
        raise ValueError("Expected GTNH CropsNH 2.0.143")
    result = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(result, "w") as dst:
        target = "com/gtnewhorizon/cropsnh/CropsNH.class"
        body = src.read(target)
        # invokestatic #163 TiCCompatHandler.onInit:()V -> three NOPs. No stack or offset changes.
        call = bytes.fromhex("b800a3")
        if body.count(call) != 1:
            raise ValueError("Unexpected CropsNH initialization")
        for entry in src.infolist():
            content = body.replace(call, bytes(3)) if entry.filename == target else src.read(entry)
            dst.writestr(entry, content)
    return result.getvalue()
