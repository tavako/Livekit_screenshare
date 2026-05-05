import os
from aiohttp import web
from livekit import api
import ssl
# Default credentials for local LiveKit server
LIVEKIT_API_KEY = os.environ.get("LIVEKIT_API_KEY", "devkey")
LIVEKIT_API_SECRET = os.environ.get("LIVEKIT_API_SECRET", "secret")

app = web.Application()

async def index(request):
    filepath = os.path.join(os.path.dirname(__file__), 'index.html')
    with open(filepath, 'r') as f:
        return web.Response(text=f.read(), content_type='text/html')

async def get_token(request):
    identity = request.query.get('identity', 'anonymous')
    # Determine if user is broadcasting or watching
    is_broadcaster = request.query.get('is_broadcaster', 'false').lower() == 'true'
    
    grant = api.VideoGrants(
        room="live-stream-room",
        room_join=True,
        can_publish=is_broadcaster,
        can_publish_data=True,
        can_subscribe=True,
    )
    
    token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
    token = token.with_identity(identity).with_name(identity).with_grants(grant)
    
    return web.json_response({'token': token.to_jwt()})
base_dir = os.path.dirname(__file__)
static_dir = os.path.join(base_dir, 'static')
os.makedirs(static_dir, exist_ok=True) # Ensure the directory exists

app.router.add_get('/', index)
app.router.add_get('/token', get_token)
# Add this line to serve the JS file locally
app.router.add_static('/static/', path=static_dir, name='static')

if __name__ == '__main__':
    # You can wrap this in SSL context as before if needed
    ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ssl_context.load_cert_chain('cert.pem', 'key.pem')
    web.run_app(app, host='0.0.0.0', port=5000, ssl_context=ssl_context)
