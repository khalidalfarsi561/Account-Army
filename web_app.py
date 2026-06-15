import streamlit as st
import requests
import json

# إعدادات الصفحة الأساسية (تظهر في علامة تبويب المتصفح)
st.set_page_config(
    page_title="Instagram Liker Bot",
    page_icon="🚀",
    layout="centered"
)

# دالة إرسال اللايك الأساسية
def send_instagram_like(session_id, csrf_token, actor_id, media_id, tracking_token):
    url = 'https://www.instagram.com/api/graphql'
    
    cookies = {
        'datr': 'k1vjaf17WFu6ixh8E_8BVTK5',
        'ig_did': '5CB9E916-49BB-4144-BAC0-C8257292BFF4',
        'mid': 'aeNbkwALAAGmHchuH2P2aGK3y6g9',
        'csrftoken': csrf_token,
        'ds_user_id': actor_id,
        'sessionid': session_id,
    }

    headers = {
        'accept': '*/*',
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://www.instagram.com',
        'referer': f'https://www.instagram.com/reels/{media_id}/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'x-csrftoken': csrf_token,
        'x-fb-friendly-name': 'usePolarisLikeMediaXIGLikeMutation',
        'x-ig-app-id': '936619743392459',
    }

    variables = {
        "input": {
            "actor_id": actor_id,
            "client_mutation_id": "2",
            "container_module": "reels_tab",
            "media_id": media_id,
            "tracking_token": tracking_token
        }
    }

    data = {
        'av': actor_id,
        '__d': 'www', '__user': '0', '__a': '1', '__req': '22',
        'variables': json.dumps(variables),
        'doc_id': '27182485238052618'
    }

    try:
        response = requests.post(url, cookies=cookies, headers=headers, data=data)
        return response
    except Exception as e:
        return str(e)


# --- تصميم واجهة موقع الويب (UI) ---

st.title("📸 Instagram Reel Liker Bot")
st.write("تحكم بحسابك وأرسل تسجيلات الإعجاب للمقاطع عبر هذه الواجهة السهلة.")
st.markdown("---")

# القسم الأول: بيانات الحساب الشخصي
st.subheader("🔑 بيانات الحساب الشخصي (تستخرج من المتصفح)")

# وضعنا قيمك الافتراضية هنا لتسهيل الاستخدام
session_id = st.text_input("Session ID", value="26380581983%3AvqdF1i92mM29UQ%3A15%3AAYh4wkNDHW3pKkasg3sdqGaVzxlsS4RTzBZd00qFYA", type="password")
csrf_token = st.text_input("CSRF Token", value="5fUmEccvSNMbInGdekW70PEQ8YNCb9y1")
actor_id = st.text_input("Actor ID (Your User ID)", value="17841426339517572")

st.markdown("---")

# القسم الثاني: بيانات الفيديو المستهدف
st.subheader("🎯 الفيديو المستهدف")

media_id = st.text_input("Media ID (معرّف المقطع المراد عمل لايك له)", placeholder="مثال: 3852537549151848720")
tracking_token = st.text_area("Tracking Token (اختياري - يمكنك تركه فارغاً)", placeholder="ضع هنا التوكن التابع للمقطع إن وجد...")

st.markdown("<br>", unsafe_allow_html=True)

# زر التشغيل التفاعلي
if st.button("إرسال الإعجاب الآن 🚀", use_container_width=True):
    if not session_id or not csrf_token or not actor_id or not media_id:
        st.error("⚠️ الرجاء تعبئة جميع الحقول الأساسية قبل الإرسال!")
    else:
        # عرض شريط تحميل متحرك أثناء معالجة الطلب
        with st.spinner("جاري الاتصال بخوادم إنستغرام وإرسال الطلب..."):
            res = send_instagram_like(session_id, csrf_token, actor_id, media_id, tracking_token)
            
            # معالجة استجابة السيرفر
            if isinstance(res, requests.Response):
                if res.status_code == 200:
                    try:
                        res_json = res.json()
                        has_liked = res_json.get('data', {}).get('xig_media_like', {}).get('media', {}).get('has_liked', False)
                        if has_liked:
                            st.success(f"✅ تم تسجيل الإعجاب بنجاح للمنشور: {media_id}")
                            st.balloons() # تأثير بالونات احتفالي بمناسبة النجاح!
                        else:
                            st.warning("⚠️ استجابة غير متوقعة (قد يكون اللايك مسجل بالفعل أو الجلسة انتهت)")
                            st.json(res_json)
                    except:
                        st.error("❌ فشل السيرفر في الرد بصيغة JSON متوقعة.")
                        st.code(res.text)
                else:
                    st.error(f"❌ فشل الطلب بالكامل بكود حالة: {res.status_code}")
                    st.code(res.text)
            else:
                st.error(f"❌ حدث خطأ غير متوقع أثناء الاتصال: {res}")