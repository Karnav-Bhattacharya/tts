PUNCT = {".","?","!","\n"}

def chunk_stream(token_stream):

    buffer = ""

    for token in token_stream:

        buffer += token
        yield ("text", token)

        if any(p in token for p in PUNCT) or len(buffer) > 120:

            yield ("speech", buffer.strip())
            buffer = ""

    if buffer:
        yield ("speech", buffer)