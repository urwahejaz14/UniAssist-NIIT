
"""
UniAssist - Main Flask Webhook
Receives Dialogflow requests and returns chatbot responses.
"""

from flask import Flask, request, jsonify
from webhook.services.intent_handler import build_response

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "UniAssist - NIIT Student Helpdesk",
        "status": "running",
        "message": "UniAssist webhook is ready."
    }), 200


@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "fulfillmentText": "Invalid request. Please try again."
            }), 400

        query_result = data.get("queryResult", {})

        if not isinstance(query_result, dict):
            return jsonify({
                "fulfillmentText": "Invalid Dialogflow request."
            }), 400

        intent_data = query_result.get("intent", {})
        if not isinstance(intent_data, dict):
            intent_data = {}

        intent_name = intent_data.get("displayName", "")
        parameters = query_result.get("parameters", {})

        if not intent_name:
            return jsonify({
                "fulfillmentText": "I could not identify your inquiry."
            }), 400

        response_text = build_response(intent_name, parameters)

        return jsonify({
            "fulfillmentText": response_text
        }), 200

    except Exception:
        app.logger.exception("An error occurred while processing the webhook.")

        return jsonify({
            "fulfillmentText": (
                "Sorry, something went wrong. "
                "Please try again or contact university administration."
            )
        }), 500


if __name__ == "__main__":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
