from flask import Flask, request, jsonify
import json

app = Flask(__name__)

blocked_ips = []

@app.route("/packet", methods=["POST"])
def receive_packet():

    data = request.json

    src_ip = data["src_ip"]
    length = data["packet_length"]

    print("Received packet from:", src_ip)

    if length > 1000:
        print("Suspicious traffic detected!")

        blocked_ips.append(src_ip)

        with open("blocked_ips.json","w") as f:
            json.dump(blocked_ips,f)

        return jsonify({
            "status":"suspicious",
            "action":"block_ip"
        })

    return jsonify({
        "status":"normal"
    })

app.run(host="0.0.0.0", port=8000)
