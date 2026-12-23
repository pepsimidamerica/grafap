"""
Manual tests for grafap.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(".env")

from grafap._client import GrafapClient

# async def test_get_file():
#     res = await client.doclib_file_via_url_return(os.environ["TEST_FILE_URL"])
#     return res


if __name__ == "__main__":
    """
    Random tests.
    """
    client = GrafapClient.interactive(
        tenant_id=os.environ["GRAPH_TENANT_ID"],
        client_id=os.environ["GRAPH_CLIENT_ID"],
        sp_site=os.environ["SP_SITE"],
    )
    import asyncio

    import jwt

    asyncio.run(client._ensure_graph_token())
    print(
        jwt.decode(client._graph_token, options={"verify_signature": False}).get("scp")
    )

#     pass
