import telebot
from telebot import types
import os
import time
import sqlite3
import datetime

# ============ НАСТРОЙКИ ============
TOKEN = os.environ.get('BOT_TOKEN', '8318494486:AAF0LrXo571dhK6dFCfPzZSt_PshjXPo7dY')
bot = telebot.TeleBot(TOKEN)

ADMIN_IDS = [5483310291]
SUPPORT_USERNAME = "@K4DRIZNAY07"

# ============ БАЗА ДАННЫХ ============
def init_db():
    conn = sqlite3.connect('shop.db')
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        first_name TEXT,
        reg_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        product_name TEXT,
        duration TEXT,
        price INTEGER,
        quantity INTEGER,
        total INTEGER,
        status TEXT DEFAULT 'ожидает оплаты',
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    conn.commit()
    conn.close()

init_db()

def save_user(user_id, username, first_name):
    conn = sqlite3.connect('shop.db')
    c = conn.cursor()
    c.execute('INSERT OR IGNORE INTO users (user_id, username, first_name) VALUES (?, ?, ?)',
              (user_id, username, first_name))
    conn.commit()
    conn.close()

def save_order(user_id, product_name, duration, price, quantity):
    total = price * quantity
    conn = sqlite3.connect('shop.db')
    c = conn.cursor()
    c.execute('INSERT INTO orders (user_id, product_name, duration, price, quantity, total) VALUES (?, ?, ?, ?, ?, ?)',
              (user_id, product_name, duration, price, quantity, total))
    order_id = c.lastrowid
    conn.commit()
    conn.close()
    return order_id

# ============ ТВОЙ ОСНОВНОЙ КОД ============
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    
    save_user(user_id, username, first_name)
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('🛍️ Каталог')
    btn2 = types.KeyboardButton('Мой кабинет⚡️')
    btn3 = types.KeyboardButton('👮‍♀️Тех.Поддержка')
    btn4 = types.KeyboardButton('Как купить❓')
    btn5 = types.KeyboardButton('☁️Отзывы / файлы')
    
    if user_id in ADMIN_IDS:
        btn6 = types.KeyboardButton('🔧 Админ-панель')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    else:
        markup.add(btn1, btn2, btn3, btn4, btn5)
    
    bot.send_message(message.chat.id, 'Добро пожаловать! Выберите действие:', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == '🛍️ Каталог')
def catalog(message):
    save_user(message.from_user.id, message.from_user.username, message.from_user.first_name)
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton('PUBG MOBILE', callback_data='pubg')
    markup.add(btn1)
    bot.send_message(message.chat.id, 'Выберите категорию:', reply_markup=markup)

# ============ ВСТАВЬ СЮДА ВСЕ СВОИ ФУНКЦИИ ИЗ СТАРОГО КОДА ============
# Скопируй сюда ВСЕ функции из твоего кода, начиная с pubg_category и до конца

# ============ УЛУЧШЕННЫЕ ФУНКЦИИ ПОКУПКИ ============
@bot.callback_query_handler(func=lambda call: any(call.data.startswith(prefix) for prefix in ['zolo_', 'uki_', 'impact_', 'nasa_', 'jarvis_', 'blaster_', 'ios_star_', 'kernel_']))
def show_buy_options(call):
    save_user(call.from_user.id, call.from_user.username, call.from_user.first_name)
    bot.answer_callback_query(call.id)
    parts = call.data.split('_')
    cheat_name = parts[0]
    days = parts[1]
    
    names = {
        'zolo': 'ZOLO', 'uki': 'UKI MOD', 'impact': 'IMPACT',
        'nasa': 'NASA MOD', 'jarvis': 'JARVIS MOD', 'blaster': 'GAME BLASTER',
        'ios': 'IOS STAR', 'kernel': 'H3 KERNEL'
    }
    
    prices = {
        '1': 170, '3': 400, '7': 700, '14': 1200, '30': 2000, '60': 3500,
        'ios_star_1': 180, 'ios_star_7': 700, 'ios_star_30': 1500,
        'kernel_1': 170, 'kernel_7': 800, 'kernel_30': 1500
    }
    
    if cheat_name == 'ios' and days == 'star':
        cheat_name = 'ios_star'
        days = parts[2]
    
    price_key = f"{cheat_name}_{days}" if cheat_name in ['ios_star', 'kernel'] else days
    price = prices.get(price_key, prices.get(days, 0))
    
    display_name = names.get(cheat_name, cheat_name.upper())
    if cheat_name == 'ios_star':
        display_name = 'IOS STAR'
    
    description = f"""📃 Товар: {display_name} {days} день
💰 Цена: {price}₽ 

Выберите количество:"""
    
    markup = types.InlineKeyboardMarkup(row_width=3)
    for i in range(1, 10):
        markup.add(types.InlineKeyboardButton(str(i), callback_data=f'buy_{cheat_name}_{days}_{i}'))
    
    if cheat_name in ['zolo', 'uki', 'impact', 'nasa', 'jarvis', 'blaster']:
        back_data = cheat_name + ('_mod' if cheat_name in ['uki', 'nasa', 'jarvis'] else '')
    elif cheat_name == 'ios_star':
        back_data = 'ios_star'
    elif cheat_name == 'kernel':
        back_data = 'h3_kernel'
    else:
        back_data = 'pubg_android'
    
    markup.add(types.InlineKeyboardButton('Назад', callback_data=back_data))
    bot.send_message(call.message.chat.id, description, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith('buy_'))
def handle_buy(call):
    save_user(call.from_user.id, call.from_user.username, call.from_user.first_name)
    bot.answer_callback_query(call.id)
    
    parts = call.data.split('_')
    if len(parts) >= 4:
        cheat_name = parts[1]
        days = parts[2]
        quantity = int(parts[3])
        
        names = {
            'zolo': 'ZOLO', 'uki': 'UKI MOD', 'impact': 'IMPACT',
            'nasa': 'NASA MOD', 'jarvis': 'JARVIS MOD', 'blaster': 'GAME BLASTER',
            'ios': 'IOS STAR', 'kernel': 'H3 KERNEL', 'ios_star': 'IOS STAR'
        }
        
        prices = {
            '1': 170, '3': 400, '7': 700, '14': 1200, '30': 2000, '60': 3500,
            'ios_star_1': 180, 'ios_star_7': 700, 'ios_star_30': 1500,
            'kernel_1': 170, 'kernel_7': 800, 'kernel_30': 1500
        }
        
        if cheat_name == 'ios' and days == 'star':
            cheat_name = 'ios_star'
            days = parts[2]
        
        price_key = f"{cheat_name}_{days}" if cheat_name in ['ios_star', 'kernel'] else days
        price = prices.get(price_key, prices.get(days, 0))
        
        display_name = names.get(cheat_name, cheat_name.upper())
        if cheat_name == 'ios_star':
            display_name = 'IOS STAR'
        
        total_price = price * quantity
        
        # Сохраняем заказ
        order_id = save_order(call.from_user.id, display_name, f"{days} день", price, quantity)
        
        payment_message = f"""✅ ЗАКАЗ #{order_id}

📦 Товар: {display_name} {days} день
🔢 Количество: {quantity} шт.
💰 Цена: {price}₽
💵 ИТОГО: {total_price}₽

━━━━━━━━━━━━━━
💳 РЕКВИЗИТЫ:

💳 Карта: 2202 2084 8775 1167
👤 Гусейнов Ю.
📱 Перевод: 79604239324

━━━━━━━━━━━━━━
📝 ИНСТРУКЦИЯ:
1. Переведите {total_price}₽ на реквизиты
2. Отправьте скриншот: {SUPPORT_USERNAME}
3. Укажите: "{display_name} {days} день, {quantity} шт."
4. Ожидайте ключ 15-30 минут

⚠️ Сохраняйте скриншот!"""
        
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn1 = types.InlineKeyboardButton('✅ Я оплатил', callback_data=f'paid_{order_id}')
        btn2 = types.InlineKeyboardButton('↩️ Назад', callback_data=f'show_{cheat_name}_{days}')
        markup.add(btn1, btn2)
        
        bot.send_message(call.message.chat.id, payment_message, reply_markup=markup)
        
        # Уведомление админу
        for admin_id in ADMIN_IDS:
            try:
                bot.send_message(admin_id, f"🆕 Новый заказ #{order_id}\nТовар: {display_name}\nСумма: {total_price}₽\nОт: @{call.from_user.username or 'без username'}")
            except:
                pass

@bot.callback_query_handler(func=lambda call: call.data.startswith('paid_'))
def handle_paid(call):
    save_user(call.from_user.id, call.from_user.username, call.from_user.first_name)
    bot.answer_callback_query(call.id, "✅ Заказ принят! Отправьте скриншот.")
    
    order_id = call.data.split('_')[1]
    
    confirmation = f"""✅ Заказ #{order_id} принят!

📩 Скриншот отправлен: {SUPPORT_USERNAME}

⏳ Ожидайте ключ 15-30 минут."""
    
    bot.send_message(call.message.chat.id, confirmation)

@bot.callback_query_handler(func=lambda call: call.data == 'back_catalog')
def back_to_catalog(call):
    save_user(call.from_user.id, call.from_user.username, call.from_user.first_name)
    bot.answer_callback_query(call.id)
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton('PUBG MOBILE', callback_data='pubg')
    markup.add(btn1)
    bot.send_message(call.message.chat.id, 'Выберите категорию:', reply_markup=markup)

# ============ ОСТАЛЬНЫЕ ФУНКЦИИ ============
@bot.message_handler(func=lambda message: message.text == 'Мой кабинет⚡️')
def my_account(message):
    save_user(message.from_user.id, message.from_user.username, message.from_user.first_name)
    bot.send_message(message.chat.id, "📦 Ваши заказы будут здесь\n\n💳 Реквизиты:\n2202 2084 8775 1167\nГусейнов Ю.\n79604239324")

@bot.message_handler(func=lambda message: message.text == '👮‍♀️Тех.Поддержка')
def support(message):
    save_user(message.from_user.id, message.from_user.username, message.from_user.first_name)
    bot.send_message(message.chat.id, f"👮‍♀️ Тех. поддержка: {SUPPORT_USERNAME}")

@bot.message_handler(func=lambda message: message.text == 'Как купить❓')
def how_to_buy(message):
    save_user(message.from_user.id, message.from_user.username, message.from_user.first_name)
    bot.send_message(message.chat.id, f"📋 1. Выберите товар\n2. Оплатите\n3. Отправьте скриншот {SUPPORT_USERNAME}\n4. Получите ключ")

@bot.message_handler(func=lambda message: message.text == '☁️Отзывы / файлы')
def reviews(message):
    save_user(message.from_user.id, message.from_user.username, message.from_user.first_name)
    bot.send_message(message.chat.id, "📝 Отзывы и файлы доступны по запросу")

@bot.message_handler(func=lambda message: message.text == '🔧 Админ-панель' and message.from_user.id in ADMIN_IDS)
def admin_panel(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton('📊 Статистика', callback_data='admin_stats')
    btn2 = types.InlineKeyboardButton('📦 Заказы', callback_data='admin_orders')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, "🔧 Админ-панель", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == 'admin_stats' and call.from_user.id in ADMIN_IDS)
def admin_stats(call):
    conn = sqlite3.connect('shop.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM users")
    users = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM orders")
    orders = c.fetchone()[0]
    conn.close()
    
    bot.send_message(call.message.chat.id, f"📊 Статистика:\n👥 Пользователей: {users}\n📦 Заказов: {orders}")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    bot.send_message(message.chat.id, "Используйте кнопки меню")

# ============ ЗАПУСК ============
if __name__ == "__main__":
    print("🟢 Бот запущен...")
    while True:
        try:
            bot.polling(none_stop=True, timeout=60)
        except Exception as e:
            print(f"🔴 Ошибка: {e}")
            time.sleep(30)