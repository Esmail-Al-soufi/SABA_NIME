<<<<<<< HEAD
import json
import os
import uuid
from flask import Flask, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "store_data.json")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")

os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXTENSIONS = {
    "png", "jpg", "jpeg", "webp", "gif",
    "mp4", "webm", "ogg",
    "mp3", "wav", "m4a", "aac"
}

app = Flask(__name__, static_folder=BASE_DIR, static_url_path="")

DEFAULT_DATA = {
    "media": {
        "iconUrl": "صور/IMG-20261201-WA7866.jpg",
        "videoUrl": "الاصوات/c17cd39bcc025df37928ca774a01888b_1776956561283.mp4",
        "audioEnabled": True,
        "volume": 80,
        "musicStyle": "sakura_piano",
        "musicUrl": "",
        "calmVolume": 35
    },
    "clientsCount": 24,
    "siteInfo": {
        "aboutUs": "نحن SABA-NIME، أول متجر أنمي في اليمن يجمع بين عراقة الحضارة وعالم الأنمي.",
        "transferNumber": "777821666",
        "transferChannel": "الكريمي / المحافظ",
        "additionNote": "سيتم إرسال إشعار فوري بالطلب على واتساب الإدارة لتأكيد التحويل."
    },
    "news": [
        {
            "id": 1,
            "title": "🔥 الإعلان عن الموسم الجديد من قاتل الشياطين!",
            "summary": "ترقبوا أقوى المواجهات في قلعة اللانهاية مع تحريك أسطوري وتفاصيل مذهلة لعشاق تانجيرو والهاشيرا.",
            "type": "image",
            "mediaUrl": "",
            "linkUrl": ""
        }
    ],
    "finance": [
        {"id": 1, "label": "الأسبوع 1", "profit": 1500, "loss": 350},
        {"id": 2, "label": "الأسبوع 2", "profit": 2300, "loss": 500},
        {"id": 3, "label": "الأسبوع 3", "profit": 1900, "loss": 650},
        {"id": 4, "label": "الأسبوع 4", "profit": 3200, "loss": 400}
    ],
    "store": [
        {
            "id": 1,
            "name": "مجسم حركي ناروتو أوزوماكي",
            "category": "مجسمات",
            "price": 500,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "だってばよ！俺はうずまきナルト、火影になる男だ！",
            "arMeaning": "داتّيبايو! أنا ناروتو أوزوماكي، الرجل الذي سيصبح الهوكاجي!",
            "sound": "",
            "voiceType": "naruto"
        },
        {
            "id": 2,
            "name": "مجسم حركي لوفي الجير الخامس",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i5.walmartimages.com/asr/32ba9a4d-ec4d-4d26-b15d-b865b7a79861.0687e16c1c526207dfeab78a5ae3027d.jpeg",
            "jpSpeech": "海賊王に俺はなる！",
            "arMeaning": "أنا من سيصبح ملك القراصنة!",
            "sound": "",
            "voiceType": "luffy"
        },
        {
            "id": 3,
            "name": "مجسم حركي رورونوا زورو",
            "category": "مجسمات",
            "price": 500,
            "img": "https://www.sideshow.com/cdn-cgi/image/height=850,quality=90,f=auto/https://www.sideshow.com/storage/product-images/916017/jimei-palace-marvel-roronoa-zoro-premium-version-statue-gallery-6aa06921d93f0.jpg",
            "jpSpeech": "三刀流！世界一の剣豪になる！",
            "arMeaning": "أسلوب السيوف الثلاثة! سأصبح أعظم سياف في العالم!",
            "sound": "",
            "voiceType": "zoro"
        },
        {
            "id": 4,
            "name": "مجسم حركي تانجيرو كامادو",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i.ebayimg.com/images/g/aZMAAOSwvRdhzKzo/s-l1200.jpg",
            "jpSpeech": "ヒノカミ神楽！絶対に諦めない！",
            "arMeaning": "هينوكامي كاغورا! لن أستسلم أبداً!",
            "sound": "",
            "voiceType": "tanjiro"
        },
        {
            "id": 5,
            "name": "مجسم حركي بطل دث نوت (لايت وريوك)",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i.ebayimg.com/images/g/3KAAAOSwUqhiBgJf/s-l1200.jpg",
            "jpSpeech": "私が正義だ。新世界の神になる。",
            "arMeaning": "أنا العدالة.. سأصبح إله العالم الجديد.",
            "sound": "",
            "voiceType": "deathnote"
        },
        {
            "id": 6,
            "name": "مجسم حركي صغير للمكتب",
            "category": "مجسمات",
            "price": 100,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "行くぞ！サバアニメ！",
            "arMeaning": "هيا بنا! إلى متجر سبأ أنمي!",
            "sound": "",
            "voiceType": "naruto"
        },
        {
            "id": 7,
            "name": "تيشيرت أنمي ساموراي أسود",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://i.etsystatic.com/53678074/r/il/e02fe7/6223569485/il_fullxfull.6223569485_e5vd.jpg",
            "sound": ""
        },
        {
            "id": 8,
            "name": "تيشيرت زورو أوفرسايز",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://animemart.in/cdn/shop/files/Roronoa_Zoro_Oversized_T-Shirt_Back.jpg?v=1775286713",
            "sound": ""
        },
        {
            "id": 9,
            "name": "تيشيرت ناروتو هوكاجي",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://i.etsystatic.com/53678074/r/il/e02fe7/6223569485/il_fullxfull.6223569485_e5vd.jpg",
            "sound": ""
        },
        {
            "id": 10,
            "name": "تيشيرت دث نوت الخاص",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://animemart.in/cdn/shop/files/Roronoa_Zoro_Oversized_T-Shirt_Back.jpg?v=1775286713",
            "sound": ""
        },
        {
            "id": 11,
            "name": "سلسلة أنمي مزدوجة",
            "category": "سلاسل",
            "price": 100,
            "img": "https://i.etsystatic.com/43931911/r/il/f55b61/6842503317/il_570xN.6842503317_t1ys.jpg",
            "sound": ""
        },
        {
            "id": 12,
            "name": "بوستر أنمي فني كبير",
            "category": "بوسترات",
            "price": 100,
            "img": "https://i.etsystatic.com/43931911/r/il/f55b61/6842503317/il_570xN.6842503317_t1ys.jpg",
            "sound": ""
        }
    ],
    "trade": [
        {
            "id": 101,
            "name": "مجسم حركي لوفي مستعمل بحالة ممتازة",
            "category": "مجسمات",
            "price": 100,
            "img": "https://i5.walmartimages.com/asr/32ba9a4d-ec4d-4d26-b15d-b865b7a79861.0687e16c1c526207dfeab78a5ae3027d.jpeg",
            "jpSpeech": "ゴムゴムの冒険だ！",
            "arMeaning": "مغامرة مطاطية جديدة!",
            "sound": "",
            "voiceType": "luffy"
        },
        {
            "id": 102,
            "name": "مجسم حركي ناروتو مستعمل نظيف",
            "category": "مجسمات",
            "price": 100,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "螺旋丸！諦めるな！",
            "arMeaning": "راسينغان! لا تستسلم!",
            "sound": "",
            "voiceType": "naruto"
        }
    ],
    "characters": [],
    "customTabs": []
}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def deep_merge_defaults(loaded):
    merged = json.loads(json.dumps(DEFAULT_DATA))
    if not isinstance(loaded, dict):
        return merged

    if isinstance(loaded.get("media"), dict):
        merged["media"].update(loaded["media"])

    if isinstance(loaded.get("siteInfo"), dict):
        merged["siteInfo"].update(loaded["siteInfo"])

    if "clientsCount" in loaded:
        try:
            merged["clientsCount"] = max(0, int(loaded["clientsCount"]))
        except (TypeError, ValueError):
            pass

    for key in ["store", "trade", "characters", "customTabs", "finance", "news"]:
        if isinstance(loaded.get(key), list):
            merged[key] = loaded[key]

    return merged


def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return json.loads(json.dumps(DEFAULT_DATA))
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return deep_merge_defaults(raw)
    except Exception:
        return json.loads(json.dumps(DEFAULT_DATA))


def save_data(payload):
    merged = deep_merge_defaults(payload)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)
    return merged


@app.route("/")
def serve_index():
    for fname in ["index_3.html", "index.html", "index_4.html", "index_2.html"]:
        if os.path.exists(os.path.join(BASE_DIR, fname)):
            return send_from_directory(BASE_DIR, fname)
    return "لم يتم العثور على ملف index_3.html بجانب server_2.py", 404


@app.route("/uploads/<path:filename>")
def serve_uploads(filename):
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/api/data", methods=["GET", "POST"])
def handle_api_data():
    if request.method == "GET":
        return jsonify(load_data())

    payload = request.get_json(silent=True) or {}
    saved = save_data(payload)
    return jsonify({"ok": True, "status": "ok", "data": saved})


@app.route("/api/upload", methods=["POST"])
def handle_upload():
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"ok": False, "error": "لم يتم إرسال ملف"}), 400

    if not allowed_file(file.filename):
        return jsonify({"ok": False, "error": "نوع الملف غير مدعوم"}), 400

    safe_name = secure_filename(file.filename)
    ext = safe_name.rsplit(".", 1)[1].lower() if "." in safe_name else "bin"
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    save_path = os.path.join(UPLOAD_DIR, unique_name)
    file.save(save_path)

    return jsonify({
        "ok": True,
        "status": "ok",
        "url": f"/uploads/{unique_name}",
        "filename": unique_name
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
=======
import json
import os
import uuid
from flask import Flask, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "store_data.json")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")

os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXTENSIONS = {
    "png", "jpg", "jpeg", "webp", "gif",
    "mp4", "webm", "ogg",
    "mp3", "wav", "m4a", "aac"
}

app = Flask(__name__, static_folder=BASE_DIR, static_url_path="")

DEFAULT_DATA = {
    "media": {
        "iconUrl": "صور/IMG-20261201-WA7866.jpg",
        "videoUrl": "الاصوات/c17cd39bcc025df37928ca774a01888b_1776956561283.mp4",
        "audioEnabled": True,
        "volume": 80,
        "musicStyle": "sakura_piano",
        "musicUrl": "",
        "calmVolume": 35
    },
    "clientsCount": 24,
    "siteInfo": {
        "aboutUs": "نحن SABA-NIME، أول متجر أنمي في اليمن يجمع بين عراقة الحضارة وعالم الأنمي.",
        "transferNumber": "777821666",
        "transferChannel": "الكريمي / المحافظ",
        "additionNote": "سيتم إرسال إشعار فوري بالطلب على واتساب الإدارة لتأكيد التحويل."
    },
    "news": [
        {
            "id": 1,
            "title": "🔥 الإعلان عن الموسم الجديد من قاتل الشياطين!",
            "summary": "ترقبوا أقوى المواجهات في قلعة اللانهاية مع تحريك أسطوري وتفاصيل مذهلة لعشاق تانجيرو والهاشيرا.",
            "type": "image",
            "mediaUrl": "",
            "linkUrl": ""
        }
    ],
    "finance": [
        {"id": 1, "label": "الأسبوع 1", "profit": 1500, "loss": 350},
        {"id": 2, "label": "الأسبوع 2", "profit": 2300, "loss": 500},
        {"id": 3, "label": "الأسبوع 3", "profit": 1900, "loss": 650},
        {"id": 4, "label": "الأسبوع 4", "profit": 3200, "loss": 400}
    ],
    "store": [
        {
            "id": 1,
            "name": "مجسم حركي ناروتو أوزوماكي",
            "category": "مجسمات",
            "price": 500,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "だってばよ！俺はうずまきナルト、火影になる男だ！",
            "arMeaning": "داتّيبايو! أنا ناروتو أوزوماكي، الرجل الذي سيصبح الهوكاجي!",
            "sound": "",
            "voiceType": "naruto"
        },
        {
            "id": 2,
            "name": "مجسم حركي لوفي الجير الخامس",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i5.walmartimages.com/asr/32ba9a4d-ec4d-4d26-b15d-b865b7a79861.0687e16c1c526207dfeab78a5ae3027d.jpeg",
            "jpSpeech": "海賊王に俺はなる！",
            "arMeaning": "أنا من سيصبح ملك القراصنة!",
            "sound": "",
            "voiceType": "luffy"
        },
        {
            "id": 3,
            "name": "مجسم حركي رورونوا زورو",
            "category": "مجسمات",
            "price": 500,
            "img": "https://www.sideshow.com/cdn-cgi/image/height=850,quality=90,f=auto/https://www.sideshow.com/storage/product-images/916017/jimei-palace-marvel-roronoa-zoro-premium-version-statue-gallery-6aa06921d93f0.jpg",
            "jpSpeech": "三刀流！世界一の剣豪になる！",
            "arMeaning": "أسلوب السيوف الثلاثة! سأصبح أعظم سياف في العالم!",
            "sound": "",
            "voiceType": "zoro"
        },
        {
            "id": 4,
            "name": "مجسم حركي تانجيرو كامادو",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i.ebayimg.com/images/g/aZMAAOSwvRdhzKzo/s-l1200.jpg",
            "jpSpeech": "ヒノカミ神楽！絶対に諦めない！",
            "arMeaning": "هينوكامي كاغورا! لن أستسلم أبداً!",
            "sound": "",
            "voiceType": "tanjiro"
        },
        {
            "id": 5,
            "name": "مجسم حركي بطل دث نوت (لايت وريوك)",
            "category": "مجسمات",
            "price": 500,
            "img": "https://i.ebayimg.com/images/g/3KAAAOSwUqhiBgJf/s-l1200.jpg",
            "jpSpeech": "私が正義だ。新世界の神になる。",
            "arMeaning": "أنا العدالة.. سأصبح إله العالم الجديد.",
            "sound": "",
            "voiceType": "deathnote"
        },
        {
            "id": 6,
            "name": "مجسم حركي صغير للمكتب",
            "category": "مجسمات",
            "price": 100,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "行くぞ！サバアニメ！",
            "arMeaning": "هيا بنا! إلى متجر سبأ أنمي!",
            "sound": "",
            "voiceType": "naruto"
        },
        {
            "id": 7,
            "name": "تيشيرت أنمي ساموراي أسود",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://i.etsystatic.com/53678074/r/il/e02fe7/6223569485/il_fullxfull.6223569485_e5vd.jpg",
            "sound": ""
        },
        {
            "id": 8,
            "name": "تيشيرت زورو أوفرسايز",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://animemart.in/cdn/shop/files/Roronoa_Zoro_Oversized_T-Shirt_Back.jpg?v=1775286713",
            "sound": ""
        },
        {
            "id": 9,
            "name": "تيشيرت ناروتو هوكاجي",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://i.etsystatic.com/53678074/r/il/e02fe7/6223569485/il_fullxfull.6223569485_e5vd.jpg",
            "sound": ""
        },
        {
            "id": 10,
            "name": "تيشيرت دث نوت الخاص",
            "category": "تيشيرتات",
            "price": 400,
            "img": "https://animemart.in/cdn/shop/files/Roronoa_Zoro_Oversized_T-Shirt_Back.jpg?v=1775286713",
            "sound": ""
        },
        {
            "id": 11,
            "name": "سلسلة أنمي مزدوجة",
            "category": "سلاسل",
            "price": 100,
            "img": "https://i.etsystatic.com/43931911/r/il/f55b61/6842503317/il_570xN.6842503317_t1ys.jpg",
            "sound": ""
        },
        {
            "id": 12,
            "name": "بوستر أنمي فني كبير",
            "category": "بوسترات",
            "price": 100,
            "img": "https://i.etsystatic.com/43931911/r/il/f55b61/6842503317/il_570xN.6842503317_t1ys.jpg",
            "sound": ""
        }
    ],
    "trade": [
        {
            "id": 101,
            "name": "مجسم حركي لوفي مستعمل بحالة ممتازة",
            "category": "مجسمات",
            "price": 100,
            "img": "https://i5.walmartimages.com/asr/32ba9a4d-ec4d-4d26-b15d-b865b7a79861.0687e16c1c526207dfeab78a5ae3027d.jpeg",
            "jpSpeech": "ゴムゴムの冒険だ！",
            "arMeaning": "مغامرة مطاطية جديدة!",
            "sound": "",
            "voiceType": "luffy"
        },
        {
            "id": 102,
            "name": "مجسم حركي ناروتو مستعمل نظيف",
            "category": "مجسمات",
            "price": 100,
            "img": "https://www.gkfigure.com/cdn/shop/files/1_a819f351-bbcf-4f49-8b5f-f5a507b6aa4d.jpg?v=1717517790&width=533",
            "jpSpeech": "螺旋丸！諦めるな！",
            "arMeaning": "راسينغان! لا تستسلم!",
            "sound": "",
            "voiceType": "naruto"
        }
    ],
    "characters": [],
    "customTabs": []
}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def deep_merge_defaults(loaded):
    merged = json.loads(json.dumps(DEFAULT_DATA))
    if not isinstance(loaded, dict):
        return merged

    if isinstance(loaded.get("media"), dict):
        merged["media"].update(loaded["media"])

    if isinstance(loaded.get("siteInfo"), dict):
        merged["siteInfo"].update(loaded["siteInfo"])

    if "clientsCount" in loaded:
        try:
            merged["clientsCount"] = max(0, int(loaded["clientsCount"]))
        except (TypeError, ValueError):
            pass

    for key in ["store", "trade", "characters", "customTabs", "finance", "news"]:
        if isinstance(loaded.get(key), list):
            merged[key] = loaded[key]

    return merged


def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return json.loads(json.dumps(DEFAULT_DATA))
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return deep_merge_defaults(raw)
    except Exception:
        return json.loads(json.dumps(DEFAULT_DATA))


def save_data(payload):
    merged = deep_merge_defaults(payload)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)
    return merged


@app.route("/")
def serve_index():
    for fname in ["index_3.html", "index.html", "index_4.html", "index_2.html"]:
        if os.path.exists(os.path.join(BASE_DIR, fname)):
            return send_from_directory(BASE_DIR, fname)
    return "لم يتم العثور على ملف index_3.html بجانب server_2.py", 404


@app.route("/uploads/<path:filename>")
def serve_uploads(filename):
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/api/data", methods=["GET", "POST"])
def handle_api_data():
    if request.method == "GET":
        return jsonify(load_data())

    payload = request.get_json(silent=True) or {}
    saved = save_data(payload)
    return jsonify({"ok": True, "status": "ok", "data": saved})


@app.route("/api/upload", methods=["POST"])
def handle_upload():
    file = request.files.get("file")
    if not file or not file.filename:
        return jsonify({"ok": False, "error": "لم يتم إرسال ملف"}), 400

    if not allowed_file(file.filename):
        return jsonify({"ok": False, "error": "نوع الملف غير مدعوم"}), 400

    safe_name = secure_filename(file.filename)
    ext = safe_name.rsplit(".", 1)[1].lower() if "." in safe_name else "bin"
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    save_path = os.path.join(UPLOAD_DIR, unique_name)
    file.save(save_path)

    return jsonify({
        "ok": True,
        "status": "ok",
        "url": f"/uploads/{unique_name}",
        "filename": unique_name
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
>>>>>>> a7ab3286cf94915c27126b809aed528638dc9a49
    app.run(host="0.0.0.0", port=port, debug=True)