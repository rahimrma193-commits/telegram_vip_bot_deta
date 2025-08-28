import telebot
from telebot import types

def build_bot(token, admin_id, vip_link, storage):
    bot = telebot.TeleBot(token, parse_mode='HTML', threaded=False)

    WELCOME = (
        "🎓 <b>أهلاً وسهلاً بك في قناتنا الاحترافية لتداول العملات الرقمية</b>\n\n"
        "هنا، ستجد بيئة مثالية لتطوير مهاراتك التداولية والاستثمارية، مدعومة بأدوات تحليل متقدمة "
        "واستراتيجيات مثبتة ومربحة.\n\n"
        "📈 <b>ماذا نقدم لك:</b>\n"
        "• إشارات تداول دقيقة مبنية على التحليل الفني والأساسي.\n"
        "• أدوات احترافية لتحليل الأسواق ومتابعة الفرص.\n"
        "• توجيه مباشر وإجابات على جميع الاستفسارات.\n"
        "• مجتمع متفاعل لمشاركة الخبرات والمعرفة.\n\n"
        "💳 <b>سعر الاشتراك:</b> 200$ فقط / مدى الحياة.\n\n"
        "للإنضمام، اختر طريقة الدفع المناسبة من الأزرار أدناه، ثم أرسل إثبات الدفع ليتم إضافتك فوراً إلى قناة VIP."
    )

    PAYMENTS_TEXT = {
        "paypal": "💳 الدفع عبر PayPal\n📧 mimoucanadien01@gmail.com",
        "baridi": "📱 الدفع عبر BaridiMob\n💳 00799999001806537421\n💰 (48000 Da)",
        "usdt": "💸 الدفع عبر USDT BEP20 (BSC)\n"
                "0x1aaa53596e4a3fc411bdf5c8c9c315b2253bcbda\n"
                "أو\n"
                "0x4ec85ef2dca621ed2cdd0dbed7a9ee2d5d688f20\n"
                "المبلغ: 200 USDT"
    }

    def payment_buttons():
        m = types.InlineKeyboardMarkup(row_width=2)
        m.add(
            types.InlineKeyboardButton('💳 PayPal', callback_data='paypal'),
            types.InlineKeyboardButton('📱 BaridiMob', callback_data='baridi'),
        )
        m.add(
            types.InlineKeyboardButton('💸 USDT', callback_data='usdt'),
            types.InlineKeyboardButton('📨 إرسال إثبات الدفع', callback_data='proof'),
        )
        return m

    @bot.message_handler(commands=['start'])
    def on_start(m):
        bot.send_message(m.chat.id, WELCOME, reply_markup=payment_buttons())

    @bot.callback_query_handler(func=lambda c: True)
    def on_cb(c):
        if c.data in PAYMENTS_TEXT:
            bot.send_message(c.message.chat.id, PAYMENTS_TEXT[c.data])
        elif c.data == 'proof':
            bot.send_message(c.message.chat.id, '📨 أرسل الآن إثبات الدفع (صورة أو نص).')
        bot.answer_callback_query(c.id)

    @bot.message_handler(content_types=['photo', 'text'])
    def on_proof(m):
        user = m.from_user
        username = f"@{user.username}" if user.username else (user.first_name or str(user.id))
        method = 'غير محدد'
        content = m.caption or m.text or ''

        for key in ('paypal', 'baridi', 'usdt'):
            if content and key in content.lower():
                method = key

        storage.append({
            "user_id": user.id,
            "username": username,
            "method": method,
            "content": content,
            "date": storage.now()
        })

        if m.content_type == 'photo':
            try:
                bot.forward_message(admin_id, m.chat.id, m.message_id)
            except Exception:
                pass
            bot.send_message(admin_id, f"📌 إثبات دفع (صورة) من {username}\nطريقة: {method}\nID: {user.id}")
        else:
            bot.send_message(admin_id, f"📌 إثبات دفع من {username}\nطريقة: {method}\nID: {user.id}\n---\n{content}")

        bot.send_message(m.chat.id, f"✅ تم استلام الإثبات. سيتم إضافتك إلى قناة VIP: {vip_link}")

    return bot
