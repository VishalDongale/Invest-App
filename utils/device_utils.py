import subprocess
import re

def get_connected_ios_udid():
    """
    Returns UDID of the first connected PHYSICAL iOS device.
    Ignores simulators completely.
    """
    try:
        output = subprocess.check_output(
            ["xcrun", "xctrace", "list", "devices"],
            text=True
        )

        for line in output.splitlines():
            # Physical devices contain iOS version in brackets
            # Example: iPad (17.4) (00008030-000211AA36D0A02E)
            if re.search(r"\(\d+\.\d+\)", line):
                udid = line.split("(")[-1].replace(")", "").strip()
                return udid

    except Exception as e:
        raise RuntimeError(f"Failed to detect iOS device: {e}")

    raise RuntimeError(
        "No physical iOS device detected. "
        "Connect an iPhone/iPad and trust this Mac."
    )
