import pika, json

def upload(file, fs_videos, channel, user_id):
    try:
        fid = fs_videos.put(file)
    except Exception as err:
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
            routing_key="video",
            body=json.dumps(message),
            properties=pika.BasicProperties(
                delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE
            ),
        )
        
    except Exception as err:
        print(err)
        fs_videos.delete(fid)
        return err