import pika, json, os

def upload(file, fs_videos, channel, user_id):
    try:
        fid = fs_videos.put(file)
    except Exception as err:
        print("failed to upload video to mongo")
        print(err)
        return err

    message = {
        "video_fid": str(fid),
        "mp3_fid": None,
        "user_id": user_id,
    }

    try:
        channel.basic_publish(
            exchange="",
            routing_key=os.environ.get("VIDEO_QUEUE"),
            body=json.dumps(message),
            properties=pika.BasicProperties(
                delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE
            ),
        )
        
    except Exception as err:
        print("failed to put message to queue")
        print(err)
        fs_videos.delete(fid)
        return err