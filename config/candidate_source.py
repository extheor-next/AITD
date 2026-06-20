def load_candidate_symbols(context):
    import json
    import urllib.request

    aixb_url = "http://127.0.0.1:8787/api/candidates?limit=12"
    aixb_token = "woaini"

    request = urllib.request.Request(
        aixb_url,
        headers={"Authorization": f"Bearer {aixb_token}"},
        method="GET",
    )

    with urllib.request.urlopen(request, timeout=10) as response:
        candidates = json.loads(response.read().decode("utf-8"))

    symbols = []
    for item in candidates:
        symbol = str(item).strip().upper()
        if symbol not in symbols:
            symbols.append(symbol)

    return symbols
