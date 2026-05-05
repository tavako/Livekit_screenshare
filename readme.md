simple quick to setup stream platform , using livekit , need nginx reverse proxy for wss connection , docker initiall startup command : 
sudo docker run -d --name livekit-server \
    --network host \
    -e LIVEKIT_KEYS="devkey: YOUR_DEV_KEY" \
    livekit/livekit-server \
    --bind 0.0.0.0 \
    --node-ip YOUR_SERVER_IP


also the /static/livekit-client.umd.js is locally if you have access to cdns replace it . 