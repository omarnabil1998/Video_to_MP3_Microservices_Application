import os, json, sys, requests

def notification(message):

    slack_url = os.environ.get("SLACK_URL")

    message = json.loads(message)
    user_id = message["user_id"]
    mp3_fid = message["mp3_fid"]

    message = (f"mp3 file_id: {mp3_fid} is now ready!")
    title = (f"New MP3 File")
    slack_data = {
        "username": f"user with ID {user_id}",
        "channel": "#video-to-mp3",
        "attachments": [
            {
                "fields": [
                    {
                        "title": title,
                        "value": message,
                        "short": "false",
                    }
                ]
            }
        ]
    }
    byte_length = str(sys.getsizeof(slack_data))
    headers = {'Content-Type': "application/json", 'Content-Length': byte_length}
    response = requests.post(slack_url, data=json.dumps(slack_data), headers=headers)

    print("Mail Sent")

    if response.status_code != 200:
        print(response.text)
        return response.text