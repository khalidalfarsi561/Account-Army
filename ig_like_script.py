import requests
import json

def like_instagram_reel(session_id, csrf_token, actor_id, media_id, tracking_token):
    url = 'https://www.instagram.com/api/graphql'
    
    # 1. بناء ملفات تعريف الارتباط الكاملة (Cookies) كما جاءت بالطلب
    cookies = {
        'datr': 'k1vjaf17WFu6ixh8E_8BVTK5',
        'ig_did': '5CB9E916-49BB-4144-BAC0-C8257292BFF4',
        'mid': 'aeNbkwALAAGmHchuH2P2aGK3y6g9',
        'ps_l': '1',
        'ps_n': '1',
        'dpr': '1.25',
        'csrftoken': csrf_token,
        'ds_user_id': actor_id,
        'sessionid': session_id,
        'wd': '974x732',
        'rur': '"RCD\\05426380581983\\0541813054963:01ff13d668f4675305f0a6f89644a568b013e312a2b7c60646175025553602bf6f8d0774"'
    }

    # 2. الهيدرز الكاملة والمطابقة للمتصفح (Headers)
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,ru;q=0.8',
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://www.instagram.com',
        'priority': 'u=1, i',
        'referer': f'https://www.instagram.com/reels/{media_id}/',
        'sec-ch-prefers-color-scheme': 'dark',
        'sec-ch-ua': '"Microsoft Edge";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
        'sec-ch-ua-full-version-list': '"Microsoft Edge";v="149.0.4022.62", "Chromium";v="149.0.7827.103", "Not)A;Brand";v="24.0.0.0"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-ch-ua-platform-version': '"19.0.0"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0',
        'x-asbd-id': '359341',
        'x-csrftoken': csrf_token,
        'x-fb-friendly-name': 'usePolarisLikeMediaXIGLikeMutation',
        'x-fb-lsd': 'V64s5OYdFf66KxAKk8WypX',
        'x-ig-app-id': '936619743392459',
        'x-ig-max-touch-points': '0'
    }

    # 3. تجهيز المتغيرات الديناميكية للـ GraphQL
    variables = {
        "input": {
            "actor_id": actor_id,
            "client_mutation_id": "2",
            "container_module": "reels_tab",
            "media_id": media_id,
            "tracking_token": tracking_token
        }
    }

    # 4. البيانات النصية الخام المطابقة للـ cURL (Payload)
    data = {
        'av': actor_id,
        '__d': 'www',
        '__user': '0',
        '__a': '1',
        '__req': '22',
        '__hs': '20619.HYP:instagram_web_pkg.2.1...0',
        'dpr': '1',
        '__ccg': 'GOOD',
        '__rev': '1041456785',
        '__s': 'dj645l:ubteol:y63ldk',
        '__hsi': '7651565414057033202',
        '__dyn': '7xeUjG1mxu1syaxG4Vp41twpUnwgU7SbzEdF8aUco2qwJyEiw9-1DwUx609vCwjE1EEc87m0yE462mcw5Mx62G5UswoEcE7O2l0Fwqo5W1yw9O1lwxwQzXwae4UaEW2G0AEco5G0zK5o4q1qwl81wEbUGdwtUeo9UaQ0Lo6-bwHwKG1pg2fwxyo6O1FwlAcwBwUQp6x6U42UnAwCAxW1oxe6U5q0EoKmUhw4rxO7EG3a18whE984O0XEdoCQ',
        '__csr': 'gV2Q7Yr2y4h7YAlT9EjspZi9tTVA8q9tkIyKlrHQsNWZbcCyCilrjuCGGpl8WGuGAtVqGtFqiRF2rtkrA-PqitYJcWRyHlpeF4CBjrj_OpcKAJd4V26G9mGHTlCGGgxdXiJ2oC-KFHplyoxpUhDyVp9WG8BHgGaALjnAAGE-m4AnQAfUgybBDV6HBIDHDyWyoWrryWjyWGmbBCoBGdBFeQlAAiDBnGaCF5Big9EWiQqulp8yWACBBKiqSVUyEO5puXLyazWh4jK5EgAyQ2q4EKqfgswbu01zuw2P8084U7C00NvuFo3Ww7cw2by01d8k8gKz0ooK4U2pA80gu2V2E0Rxw21E7-Vo13oboG32480BzxCgAE7O8gaUGA0z8eo0EAE3Ny5B819wgU22Cw4rF0Wg1CFUl50UD804n985lw0hKE041G1vw3fS07bP012W',
        '__hsdp': 'giB0XXk51O6aIJQRWsJEl915X7fQdHJWAHlGMCndkcl7FJyvOzO314C9F4D9aq8viVEjwwy-68hMiCJxB117AG7Z2Uc22UpFApEy2-4WK9yP2kEboqwh8K1Ww8eim0Z9FU984Saxi48562aE5mE5F0LzE5i2GfACxW0BEN1l05kBxW0L80mDwcy686y05983EU6a0_ovw2KUiw4Xw7Lxmdw3fU1tIwqxO7o0yPw',
        '__hblp': '0Hwxzo5i2226fUhGaxO48G4aXUOElzEhwHg4KA4oG8VaWK9CnxCQaz8O8iwJwzGWzHK7aB8UaWyGF4h92a8yYCtxCm9qUhQQt5xei9wxXG9yoaGCDDUC2mEGcBBzQ59Uhyqxm7EsKEKSifwKwQKGy8Gi7GxGaxnjDx-iEK3WaUCAKdGqaKqbxifKmiFETgyawXBF1-cBxmF-Q2_K8wjpE9WzV9Ekham6qBAzEy15zE8Q1AwiqwOwlopBxW3K0w8kwjoaU7y2O261jweW0SU3pwdO1Wwcy686y0qu0_8ko420m-1twmo6e1ywxUcEbU6q1qwFx67UyaBzUS0Roe87W0Zoiw-wc6EtxC1dxm1KwFwbS3i5oS1Ow2ooeQ2i8wKwNw8C17wgYwpgsxCU3exu17wQxOawxU7Pxa',
        '__sjsp': 'giB0XVc9MEsxyHbtduDbq5ighuNPZ3qBuFaRqI9BPl35hWrgHYEYwMh9yqh9OiCy7QEy4U88ec4FHopggg2Hw',
        '__comet_req': '7',
        'fb_dtsg': 'NAfywGK-Lk-6ZJVMqagH3Shm2__BOGgXLMiAjkAv-GB2L8QRvGRGTVQ:17843691127146670:1781518891',
        'jazoest': '26037',
        'lsd': 'V64s5OYdFf66KxAKk8WypX',
        '__spin_r': '1041456785',
        '__spin_b': 'trunk',
        '__spin_t': '1781518900',
        '__crn': 'comet.igweb.PolarisClipsTabDesktopProfiledContentRoute',
        'fb_api_caller_class': 'RelayModern',
        'fb_api_req_friendly_name': 'usePolarisLikeMediaXIGLikeMutation',
        'server_timestamps': 'true',
        'variables': json.dumps(variables), # هنا يتم تمرير الـ variables ديناميكياً
        'doc_id': '27182485238052618'
    }

    # إرسال الطلب ومعالجة الرد
    try:
        response = requests.post(url, cookies=cookies, headers=headers, data=data)
        
        # طباعة كود الحالة للتحقق من الاتصال
        print(f"📡 رمز استجابة الخادم: {response.status_code}")
        
        if response.status_code == 200:
            try:
                res_json = response.json()
                has_liked = res_json.get('data', {}).get('xig_media_like', {}).get('media', {}).get('has_liked', False)
                if has_liked:
                    print(f"✅ تم تسجيل الإعجاب بنجاح للمنشور: {media_id}")
                else:
                    print("⚠️ استجابة غير متوقعة من السيرفر (قد يكون اللايك مسجل مسبقاً):", res_json)
                return res_json
            except json.JSONDecodeError:
                print("❌ السيرفر لم يرسل JSON. الرد الخام هو:")
                print(response.text)
        else:
            print("❌ فشل الطلب بالكامل.")
            print(response.text)
            
    except Exception as e:
        print(f"❌ حدث خطأ غير متوقع: {e}")

# ==================== القيم الديناميكية للاختبار ====================

# استبدل هذه القيم ببيانات الجلسة الجديدة والمنشور المستهدف
SESSION_ID = "26380581983%3AvqdF1i92mM29UQ%3A15%3AAYh4wkNDHW3pKkasg3sdqGaVzxlsS4RTzBZd00qFYA" 
CSRF_TOKEN = "5fUmEccvSNMbInGdekW70PEQ8YNCb9y1"
ACTOR_ID = "17841426339517572" 

# ضع رابط الـ Reel مباشرة هنا بدلاً من المعرفات القديمة
TARGET_REEL_URL = "https://www.instagram.com/reel/C4.../" 

# كود استخراج سريع ومبسط للـ Terminal
print("🔍 جاري جلب بيانات المقطع تلقائياً...")
embed_url = f"{TARGET_REEL_URL.rstrip('/')}/embed/captioned/"
res = requests.get(embed_url, headers={'user-agent': 'Mozilla/5.0'})

if res.status_code == 200:
    try:
        extracted_media_id = res.text.split('"media_id":"')[1].split('"')[0]
        extracted_tracking_token = res.text.split('"tracking_token":"')[1].split('"')[0] if '"tracking_token":"' in res.text else ""
        
        print(f"🎯 تم الاستخراج بنجاح! الـ ID هو: {extracted_media_id}")
        # تشغيل الدالة بالبيانات المستخرجة تلقائياً
        like_instagram_reel(SESSION_ID, CSRF_TOKEN, ACTOR_ID, extracted_media_id, extracted_tracking_token)
    except IndexError:
        print("❌ فشل استخراج المعرفات، تأكد من أن الرابط صحيح والحساب عام.")
else:
    print(f"❌ فشل الاتصال بالرابط، كود الاستجابة: {res.status_code}")
