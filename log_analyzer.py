def read_logs(file):
    content = file.read().decode(
        "utf-8", errors="replace"
    )

    return content[:12000]