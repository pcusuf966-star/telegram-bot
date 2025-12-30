import telebot
import random
import string
from datetime import datetime
from telebot import types

bot = telebot.TeleBot("8510807297:AAGnOmUVKp400eu8gmfPjwItdz5XN8Pn-Sk")

admin_id = 5483310291
admin_username = "@K4DRIZNAY07"

# Базы данных
user_data = {}
pending_payments = {}
orders = {}

# База данных продуктов
products_db = {
    "game_blaster": {
        "name": "GAME BLASTER",
        "description": "🎮 **GAME BLASTER**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Простой интерфейс\n• Настройка от руки\n• Классические читы\n• Стабильная работа",
        "tariffs": [
            {"days": "1 день", "price": 200},
            {"days": "7 дней", "price": 800},
            {"days": "30 дней", "price": 2000}
        ]
    },
    "fire": {
        "name": "FIRE CHEAT",
        "description": "🔥 **FIRE CHEAT**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Современный интерфейс\n• Автонастройка\n• Расширенные функции\n• Высокая стабильность",
        "tariffs": [
            {"days": "1 день", "price": 150},
            {"days": "7 дней", "price": 700},
            {"days": "30 дней", "price": 1800}
        ]
    },
    "zolo": {
        "name": "ZOLO CHEAT",
        "description": "⚡ **ZOLO CHEAT**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Минималистичный дизайн\n• Быстрая настройка\n• Оптимизированная работа\n• Низкое потребление",
        "tariffs": [
            {"days": "1 день", "price": 180},
            {"days": "7 дней", "price": 850},
            {"days": "30 дней", "price": 2200}
        ]
    },
    "impact": {
        "name": "IMPACT VIP",
        "description": "💥 **IMPACT VIP**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Премиум интерфейс\n• Автоматическая настройка\n• Эксклюзивные функции\n• Максимальная стабильность",
        "tariffs": [
            {"days": "1 день", "price": 250},
            {"days": "7 дней", "price": 1200},
            {"days": "30 дней", "price": 3000}
        ]
    },
    "uki": {
        "name": "UKI MOD",
        "description": "🌸 **UKI MOD**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Стильный интерфейс\n• Упрощенная настройка\n• Базовые функции\n• Стабильная работа",
        "tariffs": [
            {"days": "1 день", "price": 120},
            {"days": "7 дней", "price": 600},
            {"days": "30 дней", "price": 1500}
        ]
    },
    "king": {
        "name": "KING MOD",
        "description": "👑 **KING MOD**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Королевский интерфейс\n• Расширенный функционал\n• Премиум настройки\n• Максимальная защита",
        "tariffs": [
            {"days": "1 день", "price": 199},
            {"days": "7 дней", "price": 999},
            {"days": "30 дней", "price": 2399}
        ]
    },
    "zmod": {
        "name": "Z MOD",
        "description": "⚡ **Z MOD**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Ультра-быстрая работа\n• Продвинутые функции\n• Гибкая настройка\n• Оптимизация под FPS",
        "tariffs": [
            {"days": "1 день", "price": 150},
            {"days": "3 дня", "price": 350},
            {"days": "7 дней", "price": 600},
            {"days": "14 дней", "price": 900},
            {"days": "30 дней", "price": 1200},
            {"days": "60 дней", "price": 1600}
        ]
    },
    "inferno": {
        "name": "INFERNO",
        "description": "🔥 **INFERNO**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Огненная производительность\n• Максимальная мощь\n• Расширенный функционал\n• Высокая стабильность",
        "tariffs": [
            {"days": "1 день", "price": 190},
            {"days": "7 дней", "price": 900},
            {"days": "30 дней", "price": 1800}
        ]
    },
    "jarvis": {
        "name": "JARVIS",
        "description": "🤖 **JARVIS**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Искусственный интеллект\n• Автоматическая оптимизация\n• Умные функции\n• Максимальная эффективность",
        "tariffs": [
            {"days": "1 день", "price": 140},
            {"days": "3 дня", "price": 300},
            {"days": "7 дней", "price": 600},
            {"days": "14 дней", "price": 900},
            {"days": "30 дней", "price": 1100},
            {"days": "60 дней", "price": 1500}
        ]
    },
    "anubis": {
        "name": "ANUBIS",
        "description": "🐺 **ANUBIS**\n━━━━━━━━━━━━━━━━━━━━━━\n📌 **Особенности:**\n• Обход для эмулятора\n• Игра с мобильными игроками\n• Стабильная работа\n• Простая установка",
        "tariffs": [
            {"days": "1 день", "price": 500},
            {"days": "7 дней", "price": 2500},
            {"days": "30 дней", "price": 6000}
        ]
    }
}

# Генерация ключа
def generate_license_key(product_name):
    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=11))
    
    if "GAME BLASTER" in product_name.upper():
        return f"GAMEBLAST{random_part}"
    elif "CHEAT" in product_name.upper():
        base_name = product_name.split()[0].upper()
        return f"{base_name}{random_part}"
    elif "MOD" in product_name.upper():
        base_name = product_name.split()[0].upper()
        return f"{base_name}{random_part}"
    else:
        base_name = product_name.replace(" ", "").upper()
        return f"{base_name}{random_part}"

# Генерация реферального кода
def generate_ref_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🛍️ Каталог")
    btn2 = types.KeyboardButton("☁️Отзывы / файлы")
    btn3 = types.KeyboardButton("📢 Новости")
    btn4 = types.KeyboardButton("Мой кабинет⚡️")
    btn5 = types.KeyboardButton("👮‍♀️Тех.Поддержка")
    btn6 = types.KeyboardButton("Как купить в боте")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {
            "name": message.from_user.first_name,
            "username": message.from_user.username,
            "joined": datetime.now().strftime("%d.%m.%Y"),
            "total_orders": 0,
            "balance": 0,
            "ref_code": generate_ref_code(),
            "ref_by": None,
            "ref_count": 0,
            "ref_earned": 0
        }
    
    bot.send_message(message.chat.id, "Добро пожаловать в **w1ndy shop**! Выберите действие:", reply_markup=markup, parse_mode='Markdown')

# ==================== НОВОСТИ ====================

@bot.message_handler(func=lambda message: message.text == "📢 Новости")
def news(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("📢 Наш канал", url="https://t.me/+-BUv_G-M2KRkMGYy")
    markup.add(btn)
    
    text = """📢 **Новости и обновления**

Следите за нашими новостями в канале!
Там вы найдете:
• Последние обновления читов
• Информацию о новых продуктах
• Скидки и акции
• Важные объявления

Нажмите кнопку ниже, чтобы перейти в наш канал:"""
    
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')

# ==================== ОТЗЫВЫ И ФАЙЛЫ ====================

@bot.message_handler(func=lambda message: message.text == "☁️Отзывы / файлы")
def reviews_and_files(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("📝 Самые честные отзывы", url="https://t.me/otziv_w1ndy")
    btn2 = types.InlineKeyboardButton("📁 Файлы читов", url="https://t.me/dozaobb")
    markup.add(btn1, btn2)
    
    text = """Отзывов у нас много!

- А все потому-что у нас самые лучшие пользователи 😉

Нажмите на кнопки ниже, чтобы:
📝 Посмотреть реальные отзывы наших покупателей
📁 Скачать файлы читов и инструкции"""
    
    bot.send_message(message.chat.id, text, reply_markup=markup)

# ==================== КАТАЛОГ ====================

@bot.message_handler(func=lambda message: message.text == "🛍️ Каталог")
def catalog(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("PUBG MOBILE", callback_data="pubg_mobile")
    btn2 = types.InlineKeyboardButton("Обход Эмулятора", callback_data="emulator_bypass")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, "Выберите категорию:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "pubg_mobile")
def pubg_mobile_callback(call):
    text = """📃 Категория: PUBG MOBILE
📃 Описание: ━━━━━━━━━━━━━━
Приватный чит для PUBG MOBILE, который не обнаруживается системами защит.
Мы следим за качеством продукта, за все время существования нашего проекта не было массовых блокировок
━━━━━━━━━━━━━━
Выберите ваше устройство

Прошу заметить если вы не знаете что такое РУТ значит у вас его нет"""
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("Android NRoot-Без РУТ", callback_data="android_nroot")
    btn2 = types.InlineKeyboardButton("Android Root-РУТ", callback_data="android_root")
    btn3 = types.InlineKeyboardButton("IOS", callback_data="ios_cat")
    markup.add(btn1, btn2, btn3)
    
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "emulator_bypass")
def emulator_bypass_callback(call):
    text = """📃 Категория: Обход Эмулятора🥰
📃 Описание: Обход для эмулятора позволяющий играть с мобильными игроками"""
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("ANUBIS", callback_data="anubis_info")
    markup.add(btn1)
    
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

# ANDROID NROOT
@bot.callback_query_handler(func=lambda call: call.data == "android_nroot")
def android_nroot_callback(call):
    text = """📃 Категория: Android NRoot • БЕЗ РУТ
📃 Описание: 
 Читы которые не требуют ROOT прав 

Если вы не знаете что такое ROOT права, то скорее всего у вас их нет и данная категория для вас подходит.
Ознакомьтесь с читами, у каждого разный функционал и внешний вид"""
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("GAME BLASTER", callback_data="game_blaster_info")
    btn2 = types.InlineKeyboardButton("FIRE CHEAT", callback_data="fire_info")
    btn3 = types.InlineKeyboardButton("ZOLO CHEAT", callback_data="zolo_info")
    btn4 = types.InlineKeyboardButton("IMPACT VIP", callback_data="impact_info")
    btn5 = types.InlineKeyboardButton("UKI MOD", callback_data="uki_info")
    btn6 = types.InlineKeyboardButton("KING MOD", callback_data="king_info")
    btn7 = types.InlineKeyboardButton("Z MOD", callback_data="zmod_info")
    btn8 = types.InlineKeyboardButton("INFERNO", callback_data="inferno_info")
    btn9 = types.InlineKeyboardButton("JARVIS", callback_data="jarvis_info")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9)
    
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

# ==================== ИНФОРМАЦИЯ О ПРОДУКТАХ С КНОПКАМИ ПОКУПКИ ====================

@bot.callback_query_handler(func=lambda call: call.data.endswith("_info"))
def product_info_callback(call):
    product_key = call.data.replace("_info", "")
    
    if product_key not in products_db:
        bot.answer_callback_query(call.id, "Продукт не найден")
        return
    
    product = products_db[product_key]
    
    # Создаем текст с информацией о продукте
    text = f"{product['description']}\n\n💰 **Тарифы:**"
    
    # Добавляем информацию о тарифах
    for i, tariff in enumerate(product['tariffs'], 1):
        text += f"\n{i}. {tariff['days']} - {tariff['price']}₽"
    
    # Создаем кнопки покупки
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = []
    
    for i, tariff in enumerate(product['tariffs']):
        callback_data = f"buy_{product_key}_{i}"
        button_text = f"{tariff['days']} - {tariff['price']}₽"
        buttons.append(types.InlineKeyboardButton(button_text, callback_data=callback_data))
    
    # Добавляем кнопки в зависимости от их количества
    if len(buttons) == 3:
        markup.add(buttons[0], buttons[1], buttons[2])
    elif len(buttons) == 6:
        markup.add(buttons[0], buttons[1])
        markup.add(buttons[2], buttons[3])
        markup.add(buttons[4], buttons[5])
    else:
        for btn in buttons:
            markup.add(btn)
    
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')

# ==================== ПОКУПКА ====================

@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def handle_buy_callback(call):
    try:
        # Парсим данные
        parts = call.data.split("_")
        if len(parts) < 3:
            bot.answer_callback_query(call.id, "Ошибка данных")
            return
        
        product_key = parts[1]
        tariff_index = int(parts[2]) - 1
        
        if product_key not in products_db:
            bot.answer_callback_query(call.id, "Продукт не найден")
            return
        
        product = products_db[product_key]
        
        if tariff_index >= len(product['tariffs']):
            bot.answer_callback_query(call.id, "Тариф не найден")
            return
        
        tariff = product['tariffs'][tariff_index]
        
        # Генерируем номер заказа
        user_id = call.from_user.id
        order_id = f"ORD{random.randint(100000, 999999)}"
        
        # Сохраняем ожидающую оплату
        pending_payments[user_id] = {
            "order_id": order_id,
            "product_name": product['name'],
            "price": tariff['price'],
            "duration": tariff['days'],
            "time": datetime.now().strftime("%H:%M:%S"),
            "product_key": product_key,
            "tariff_index": tariff_index
        }
        
        # Создаем сообщение об оплате
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton("✅ Я ОПЛАТИЛ", callback_data=f"paid_{order_id}")
        )
        
        payment_text = f"""
💳 **ОПЛАТА {product['name']} {tariff['days']}**

📦 Заказ: `{order_id}`
💰 Сумма: {tariff['price']}₽

🏦 **Реквизиты для оплаты:**
Карта: `2202 2084 8775 1167`
Гусейнов Ю.
Перевод: `79604239324`

📋 **Инструкция:**
1. Оплатите точную сумму: {tariff['price']}₽
2. Нажмите кнопку "✅ Я ОПЛАТИЛ"
3. Отправьте скриншот чека {admin_username}

⏱ Ожидание ключа: 5-15 минут
"""
        
        bot.edit_message_text(
            payment_text,
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode='Markdown'
        )
        bot.answer_callback_query(call.id, "Переход к оплате")
        
    except Exception as e:
        bot.answer_callback_query(call.id, "Ошибка, попробуйте снова")

@bot.callback_query_handler(func=lambda call: call.data.startswith("paid_"))
def confirm_payment(call):
    try:
        order_id = call.data.split("_")[1]
        user_id = call.from_user.id
        
        if user_id not in pending_payments:
            bot.answer_callback_query(call.id, "Заказ не найден")
            return
        
        payment_info = pending_payments[user_id]
        
        if payment_info["order_id"] != order_id:
            bot.answer_callback_query(call.id, "Неверный заказ")
            return
        
        # Сообщение пользователю
        user_text = f"""
✅ **Оплата подтверждена!**

📦 Заказ: `{order_id}`
🎮 Продукт: {payment_info['product_name']} {payment_info['duration']}
💰 Сумма: {payment_info['price']}₽

📋 **Дальнейшие действия:**
1. Отправьте скриншот чека
2. Адрес для отправки: {admin_username}
3. Ожидайте ключ 5-15 минут

⚠️ **Ключ будет отправлен только после получения чека!**
"""
        
        # Сообщение админу
        admin_text = f"""
🆕 **НОВАЯ ОПЛАТА!**

📦 Заказ: `{order_id}`
🎮 Продукт: {payment_info['product_name']} {payment_info['duration']}
💰 Сумма: {payment_info['price']}₽
👤 Покупатель: @{call.from_user.username or call.from_user.first_name}
🆔 ID: {user_id}
⏰ Время: {payment_info['time']}

📝 **Для выдачи ключа используйте:**
`/getkey {order_id}`
"""
        
        bot.edit_message_text(
            user_text,
            call.message.chat.id,
            call.message.message_id,
            parse_mode='Markdown'
        )
        
        bot.send_message(admin_id, admin_text, parse_mode='Markdown')
        bot.answer_callback_query(call.id, "Ожидайте ключ")
        
    except Exception as e:
        bot.answer_callback_query(call.id, "Ошибка, попробуйте снова")

# ==================== АДМИН КОМАНДЫ ====================

@bot.message_handler(commands=['getkey'])
def admin_send_key(message):
    if message.from_user.id != admin_id:
        bot.send_message(message.chat.id, "⛔ У вас нет прав администратора")
        return
    
    try:
        command_parts = message.text.split()
        if len(command_parts) < 2:
            bot.send_message(message.chat.id, "Использование: /getkey [номер_заказа]")
            return
        
        order_id = command_parts[1]
        
        target_user_id = None
        payment_info = None
        
        for user_id, payment in pending_payments.items():
            if payment["order_id"] == order_id:
                target_user_id = user_id
                payment_info = payment
                break
        
        if not target_user_id:
            bot.send_message(message.chat.id, f"Заказ {order_id} не найден")
            return
        
        # Генерируем ключ
        license_key = generate_license_key(payment_info['product_name'])
        
        # Сохраняем заказ
        orders[order_id] = {
            "user_id": target_user_id,
            "license_key": license_key,
            "status": "active",
            "date": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "product_name": f"{payment_info['product_name']} {payment_info['duration']}",
            "price": payment_info['price']
        }
        
        # Обновляем статистику пользователя
        if target_user_id in user_data:
            user_data[target_user_id]["total_orders"] = user_data[target_user_id].get("total_orders", 0) + 1
        
        # Отправляем ключ пользователю
        user_response = f"""
🎉 **ВАШ КЛЮЧ ГОТОВ!**

📦 Заказ: `{order_id}`
🎮 Продукт: {payment_info['product_name']} {payment_info['duration']}
💰 Сумма: {payment_info['price']}₽
📅 Дата: {datetime.now().strftime("%d.%m.%Y %H:%M")}

🔑 **ЛИЦЕНЗИОННЫЙ КЛЮЧ:**
`{license_key}`

📥 **ФАЙЛЫ И ИНСТРУКЦИИ:**
Для получения файлов и инструкций нажмите кнопку ниже 👇
"""
        
        markup = types.InlineKeyboardMarkup()
        btn = types.InlineKeyboardButton("🚀 Перейти к файлам", url="https://t.me/dozaobb")
        markup.add(btn)
        
        bot.send_message(target_user_id, user_response, reply_markup=markup, parse_mode='Markdown')
        
        # Удаляем из ожидающих оплат
        del pending_payments[target_user_id]
        
        # Сообщение админу
        bot.send_message(message.chat.id, 
            f"✅ **Ключ отправлен!**\n\n"
            f"📦 Заказ: `{order_id}`\n"
            f"🔑 Ключ: `{license_key}`\n"
            f"👤 Пользователь ID: {target_user_id}",
            parse_mode='Markdown'
        )
        
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Ошибка: {e}")

@bot.message_handler(commands=['admin'])
def admin_command(message):
    if message.from_user.id != admin_id:
        bot.send_message(message.chat.id, "⛔ У вас нет прав администратора")
        return
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("📊 Статистика")
    btn2 = types.KeyboardButton("📢 Рассылка")
    btn3 = types.KeyboardButton("📦 Все заказы")
    btn4 = types.KeyboardButton("👥 Все пользователи")
    btn5 = types.KeyboardButton("💳 Ожидают ключ")
    btn6 = types.KeyboardButton("🔙 Назад в меню")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    
    bot.send_message(message.chat.id, "👑 **Админ панель**\nВыберите действие:", reply_markup=markup, parse_mode='Markdown')

# ==================== АДМИН ПАНЕЛЬ ОБРАБОТЧИКИ ====================

@bot.message_handler(func=lambda message: message.text == "📊 Статистика" and message.from_user.id == admin_id)
def admin_stats(message):
    total_users = len(user_data)
    total_orders = len(orders)
    pending_count = len(pending_payments)
    
    today = datetime.now().strftime("%d.%m.%Y")
    today_orders = sum(1 for order in orders.values() if order['date'].startswith(today))
    
    total_revenue = sum(order['price'] for order in orders.values())
    today_revenue = sum(order['price'] for order in orders.values() if order['date'].startswith(today))
    
    stats_text = f"""
📊 **СТАТИСТИКА БОТА**

👥 **Пользователи:**
Всего: {total_users}
Новых за сегодня: {sum(1 for user in user_data.values() if user['joined'] == today)}

📦 **Заказы:**
Всего: {total_orders}
Сегодня: {today_orders}
Ожидают ключ: {pending_count}

💰 **Финансы:**
Общий доход: {total_revenue}₽
Доход за сегодня: {today_revenue}₽

⏰ **Время:** {datetime.now().strftime("%H:%M:%S")}
"""
    
    bot.send_message(message.chat.id, stats_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "📦 Все заказы" and message.from_user.id == admin_id)
def admin_all_orders(message):
    if not orders:
        bot.send_message(message.chat.id, "📭 Нет завершенных заказов")
        return
    
    orders_text = "📦 **ВСЕ ЗАКАЗЫ:**\n\n"
    
    for order_id, order in list(orders.items())[:20]:  # Показываем последние 20 заказов
        orders_text += f"""
🆔 Заказ: `{order_id}`
👤 ID: {order['user_id']}
🎮 Продукт: {order['product_name']}
💰 Сумма: {order['price']}₽
📅 Дата: {order['date']}
🔑 Ключ: `{order['license_key']}`
━━━━━━━━━━━━━━━━━━━━━━
"""
    
    bot.send_message(message.chat.id, orders_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "💳 Ожидают ключ" and message.from_user.id == admin_id)
def admin_pending_orders(message):
    if not pending_payments:
        bot.send_message(message.chat.id, "✅ Нет ожидающих оплат")
        return
    
    pending_text = "⏳ **ОЖИДАЮТ КЛЮЧ:**\n\n"
    
    for user_id, payment in pending_payments.items():
        pending_text += f"""
🆔 Заказ: `{payment['order_id']}`
👤 ID: {user_id}
🎮 Продукт: {payment['product_name']} {payment['duration']}
💰 Сумма: {payment['price']}₽
⏰ Время: {payment['time']}
📝 Команда: `/getkey {payment['order_id']}`
━━━━━━━━━━━━━━━━━━━━━━
"""
    
    bot.send_message(message.chat.id, pending_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "👥 Все пользователи" and message.from_user.id == admin_id)
def admin_all_users(message):
    if not user_data:
        bot.send_message(message.chat.id, "👥 Нет пользователей")
        return
    
    users_text = "👥 **ПОЛЬЗОВАТЕЛИ:**\n\n"
    
    for user_id, user in list(user_data.items())[:20]:  # Показываем последние 20 пользователей
        users_text += f"""
🆔 ID: {user_id}
👤 Имя: {user.get('name', 'Нет')}
📛 Юзернейм: @{user.get('username', 'Нет')}
📅 Регистрация: {user.get('joined', 'Нет')}
🛍️ Заказов: {user.get('total_orders', 0)}
💰 Баланс: {user.get('balance', 0)}₽
━━━━━━━━━━━━━━━━━━━━━━
"""
    
    bot.send_message(message.chat.id, users_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "📢 Рассылка" and message.from_user.id == admin_id)
def admin_broadcast_start(message):
    msg = bot.send_message(message.chat.id, "📝 **Начинаем рассылку**\n\nОтправьте сообщение для рассылки всем пользователям:", parse_mode='Markdown')
    bot.register_next_step_handler(msg, admin_broadcast_send)

def admin_broadcast_send(message):
    if message.from_user.id != admin_id:
        return
    
    broadcast_text = message.text
    success_count = 0
    fail_count = 0
    
    bot.send_message(message.chat.id, f"🚀 Начинаю рассылку для {len(user_data)} пользователей...")
    
    for user_id in user_data:
        try:
            bot.send_message(user_id, f"📢 **РАССЫЛКА ОТ АДМИНИСТРАЦИИ**\n\n{broadcast_text}", parse_mode='Markdown')
            success_count += 1
        except:
            fail_count += 1
    
    bot.send_message(message.chat.id, 
        f"✅ **Рассылка завершена!**\n\n"
        f"✅ Успешно: {success_count}\n"
        f"❌ Не удалось: {fail_count}",
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "🔙 Назад в меню" and message.from_user.id == admin_id)
def admin_back_to_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🛍️ Каталог")
    btn2 = types.KeyboardButton("☁️Отзывы / файлы")
    btn3 = types.KeyboardButton("📢 Новости")
    btn4 = types.KeyboardButton("Мой кабинет⚡️")
    btn5 = types.KeyboardButton("👮‍♀️Тех.Поддержка")
    btn6 = types.KeyboardButton("Как купить в боте")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    
    bot.send_message(message.chat.id, "Главное меню:", reply_markup=markup)

# ==================== ОСТАЛЬНЫЕ КНОПКИ ====================

@bot.message_handler(func=lambda message: message.text == "👮‍♀️Тех.Поддержка")
def support(message):
    bot.send_message(message.chat.id, f"Связь с поддержкой: {admin_username}")

@bot.message_handler(func=lambda message: message.text == "Мой кабинет⚡️")
def cabinet(message):
    user_id = message.from_user.id
    user_info = user_data.get(user_id, {})
    
    text = f"""
⚡️ **МОЙ КАБИНЕТ**

👤 ID: `{user_id}`
📛 Имя: {user_info.get('name', 'Гость')}
📅 Регистрация: {user_info.get('joined', 'Неизвестно')}

💰 **ФИНАНСЫ:**
Баланс: {user_info.get('balance', 0)}₽
Покупок: {user_info.get('total_orders', 0)}

👥 **РЕФЕРАЛЬНАЯ СИСТЕМА:**
Рефералов: {user_info.get('ref_count', 0)}
Заработано: {user_info.get('ref_earned', 0)}₽
"""
    
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "Как купить в боте")
def how_to_buy(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("📁 Файлы и инструкции", url="https://t.me/dozaobb")
    markup.add(btn)
    
    text = f"""
🛒 **КАК КУПИТЬ В БОТЕ**

1. Нажмите '🛍️ Каталог'
2. Выберите категорию
3. Выберите чит
4. Выберите тариф (1/7/30 дней)
5. Оплатите по реквизитам
6. Нажмите '✅ Я ОПЛАТИЛ'
7. Отправьте чек {admin_username}
8. Получите ключ!

💰 **РЕКВИЗИТЫ:**
Карта: `2202 2084 8775 1167`
Гусейнов Ю.
Перевод: `79604239324`

📥 **ПОСЛЕ ПОЛУЧЕНИЯ КЛЮЧА:**
Нажмите кнопку ниже для получения файлов и инструкций
"""
    
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='Markdown')

print("=" * 60)
print("🤖 Бот запущен")
print(f"👑 Админ: {admin_username}")
print(f"🔑 Админ ID: {admin_id}")
print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 60)

bot.polling(none_stop=True)
# ... весь ваш текущий код ...

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 Бот запущен")
    print(f"👑 Админ: {admin_username}")
    print(f"🔑 Админ ID: {admin_id}")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Очищаем предыдущие соединения
    try:
        bot.remove_webhook()
        print("✅ Webhook очищен")
    except:
        pass
    
    # Запускаем с обработкой ошибок
    while True:
        try:
            bot.polling(
                none_stop=True,
                timeout=60,
                skip_pending=True,  # Пропускаем старые сообщения
                interval=0
            )
        except Exception as e:
            print(f"⚠️ Ошибка: {e}")
            print("🔄 Перезапуск через 10 секунд...")
            import time
            time.sleep(10)