from flask import Flask, render_template, request, jsonify
import json
import random
import datetime
import os

app = Flask(__name__)

class ChatBot:
    def __init__(self):
        self.responses = {
            "greeting": [
                "مرحباً! كيف يمكنني مساعدتك اليوم؟ 😊",
                "أهلاً وسهلاً! أنا هنا للمساعدة 🤖",
                "السلام عليكم! تحدث معي بحرية 👋",
                "مرحبا بك! أنا البوت الذكي، ما الذي تريد أن تعرفه؟ 💬"
            ],
            "goodbye": [
                "وداعاً! أتمنى أن أكون قد ساعدتك 👋",
                "إلى اللقاء! لا تتردد في العودة أي وقت 😊",
                "مع السلامة! كان من الجميل التحدث معك 🌟",
                "وداعاً وشكراً لك! أراك لاحقاً 💫"
            ],
            "thanks": [
                "على الرحب والسعة! 😊",
                "لا شكر على واجب! 🤗",
                "أسعدني أن أساعدك! 💝",
                "دائماً في الخدمة! ✨"
            ],
            "help": [
                "يمكنني مساعدتك في: \n- الإجابة على الأسئلة العامة\n- تقديم معلومات مفيدة\n- التحدث حول مواضيع متنوعة\n- حل المشاكل البسيطة 🤔💡",
                "أنا هنا لمساعدتك! اسألني أي سؤال وسأبذل قصارى جهدي للإجابة عليه 🎯",
                "يمكنك أن تسألني عن أي شيء! أنا مصمم لتقديم المساعدة والدعم 🚀"
            ],
            "weather": [
                "آسف، لا أملك معلومات عن الطقس حالياً. يمكنك التحقق من تطبيق الطقس المحلي ☀️🌧️",
                "للأسف لا أستطيع الوصول لبيانات الطقس الآن، ولكن أنصحك بمراجعة مواقع الأرصاد الجوية 🌤️"
            ],
            "time": [
                f"الوقت الحالي هو: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ⏰",
                f"نحن الآن في: {datetime.datetime.now().strftime('%A, %B %d, %Y - %I:%M %p')} 📅"
            ],
            "joke": [
                "لماذا لا يثق المبرمجون بالسلالم؟ \nلأنها دائماً ما تكون متدرجة! 😄",
                "ما الفرق بين الكمبيوتر والإنسان؟ \nالكمبيوتر يحتاج كهرباء ليعمل، والإنسان يحتاج قهوة! ☕😂",
                "لماذا يحب المبرمجون الظلام؟ \nلأن النور يسبب bugs! 🐛💡",
                "ماذا قال الكمبيوتر عندما شعر بالبرد؟ \n'أين الـ Windows؟' 🪟❄️"
            ],
            "name": [
                "أنا البوت الذكي! يمكنك أن تناديني بأي اسم تشاء 🤖✨",
                "اسمي البوت المساعد، وأنا هنا لخدمتك! 🎭",
                "يمكنك أن تناديني 'الصديق الذكي' أو أي اسم آخر تحبه! 🧠💖"
            ],
            "default": [
                "هذا سؤال مثير للاهتمام! دعني أفكر في الأمر... 🤔",
                "لست متأكداً من الإجابة الدقيقة، لكنني أحب التحدث معك حول هذا الموضوع! 💭",
                "أحتاج لمزيد من التفاصيل لأتمكن من مساعدتك بشكل أفضل 📝",
                "سؤال جيد! هل يمكنك إعادة صياغته بشكل مختلف؟ 🔄",
                "دعني أساعدك بطريقة أخرى. هل تريد أن تخبرني المزيد عن ما تبحث عنه؟ 🎯"
            ]
        }

        self.keywords = {
            "greeting": ["مرحبا", "السلام", "أهلا", "صباح", "مساء", "hello", "hi", "hey"],
            "goodbye": ["وداعا", "باي", "مع السلامة", "goodbye", "bye", "see you"],
            "thanks": ["شكرا", "شكرك", "أشكرك", "thanks", "thank you", "merci"],
            "help": ["مساعدة", "ساعدني", "help", "مساعد"],
            "weather": ["طقس", "جو", "مطر", "شمس", "weather", "rain", "sun"],
            "time": ["وقت", "ساعة", "تاريخ", "time", "clock", "date"],
            "joke": ["نكتة", "اضحكني", "مزح", "joke", "funny", "humor"],
            "name": ["اسمك", "من أنت", "name", "who are you"]
        }

    def get_response(self, message):
        message = message.lower().strip()

        # البحث عن الكلمات المفتاحية
        for category, keywords in self.keywords.items():
            if any(keyword in message for keyword in keywords):
                return random.choice(self.responses[category])

        # إذا لم توجد كلمة مفتاحية، استخدم الرد الافتراضي
        return random.choice(self.responses["default"])

# إنشاء البوت
bot = ChatBot()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message', '')
        if not user_message:
            return jsonify({'error': 'لا توجد رسالة'}), 400

        # الحصول على رد البوت
        bot_response = bot.get_response(user_message)

        return jsonify({
            'response': bot_response,
            'timestamp': datetime.datetime.now().isoformat()
        })

    except Exception as e:
        return jsonify({'error': f'حدث خطأ: {str(e)}'}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'البوت يعمل بشكل جيد! 🤖✅'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
