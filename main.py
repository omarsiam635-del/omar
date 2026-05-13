import base64
import lzma
import cloudpickle
import zlib
import telebot
import re
import ast
import os
import marshal
import random
import io
import dis
import string
import datetime
import sys
from telebot import types
import pyfiglet
import webbrowser
# ==================== إعداد البوت ====================
#----------------------------------------------#
M = '\033[3;37m' #ابيض
L = '\033[3;36m' #ملهم
H = '\033[3;35m' # وردي
A1 = '\033[3;34m' #ازرق
M1 = '\033[3;33m' #اصفر
T = '\033[3;32m' #اخضر
h = '\033[3;31m' #احمر
E1 = '\033[3;30m' #اسود
R = '\033[3;44m' #خط ازرق
A2 = '\033[3;43m' #خط اصفر
O = '\033[3;40m' #خط اسود
M = '\033[3;37m' #ابيض
L = '\033[3;36m' #ملهم
H = '\033[3;35m' # وردي
A1 = '\033[3;34m' #ازرق
M1 = '\033[3;33m' #اصفر
T = '\033[3;32m' #اخضر
h = '\033[3;31m' #احمر
E1 = '\033[3;30m' #اسود
R = '\033[3;44m' #خط ازرق
A2 = '\033[3;43m' #خط اصفر
O = '\033[3;40m' #خط اسود
E = '\033[1;31m'
Y = '\033[1;33m'
Z = '\033[1;31m' #احمر
X = '\033[1;33m' #اصفر
Z1 = '\033[2;31m' #احمر ثاني
F = '\033[2;32m' #اخضر
A = '\033[2;34m'#اورق
C = '\033[2;35m' #وردي
S = '\033[2;36m'#سمائي
G = '\033[1;34m' #ازرق فاتح
HH='\033[1;34m' #ازرق فاتح
M = '\x1b[1;37m'#ابیض
W1 = '\x1b[1;97m'
W2 = '\x1b[38;5;120m'
W3 = '\x1b[38;5;204m'
W4 = '\x1b[38;5;150m'
W5 = '\x1b[1;33m'
W6 = '\x1b[1;31m'
W7 = "\033[1;33m"
W8 = '\x1b[2;36m'
W8 = f'\x1b[38;5;117m'
W9 = "\033[1m\033[34m"
#----------------------------------------------#

print(C+pyfiglet.figlet_format(' L9IRCH '))
telebot_token = "8126041894:AAGvV-gEjbWn5ZwlElgKn_I5j-dOo2SPrLA"
bot = telebot.TeleBot(telebot_token)
print (f'{S} ♞ '*500)
# المتغيرات المطلوبة
user_mode = {}

# كود فك الوقت
TIME_BYPASS_CODE = """
import datetime
class NoTime(datetime.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls.min
datetime.datetime = NoTime
"""

# =================================================================
#                1) تشفير/فك تشفير متعدد الطبقات
# =================================================================
def encrypt_data(data, layers=10):
    """تشفير متعدد الطبقات باستخدام (zlib + lzma + base64 + cloudpickle)"""
    encoded_data = cloudpickle.dumps(data)
    for _ in range(layers):
        encoded_data = zlib.compress(encoded_data)
        encoded_data = lzma.compress(encoded_data)
        encoded_data = base64.b64encode(encoded_data)
    return encoded_data

def base64_decompress(data):
    return base64.b64decode(data)

def lzma_decompress(data):
    return lzma.decompress(data)

def zlib_decompress(data):
    return zlib.decompress(data)

def cloudpickle_decompress(data):
    return cloudpickle.loads(data)

def decrypt_data(encoded_data, layers=10):
    """فك تشفير متعدد الطبقات باستخدام (zlib + lzma + base64 + cloudpickle)"""
    for _ in range(layers):
        encoded_data = base64_decompress(encoded_data)
        encoded_data = lzma_decompress(encoded_data)
        encoded_data = zlib_decompress(encoded_data)
    return cloudpickle_decompress(encoded_data)

def create_encrypted_file(layers=10, code=""):
    """إنشاء ملف بايثون يحتوي على كود مشفر متعدد الطبقات"""
    encrypted_code = encrypt_data(code, layers)
    encrypted_file_name = f"SWIFT_ENC_{layers}.py"
    with open(encrypted_file_name, "w", encoding="utf-8") as f:
        f.write("# ====================================\n")
        f.write("# بوت التشفير الموحد\n")
        f.write(f"# عدد الطبقات: {layers}\n")
        f.write("# ====================================\n\n")
        f.write("import base64, lzma, cloudpickle, zlib\n")
        f.write("def base64_decompress(data):\n    return base64.b64decode(data)\n")
        f.write("def lzma_decompress(data):\n    return lzma.decompress(data)\n")
        f.write("def zlib_decompress(data):\n    return zlib.decompress(data)\n")
        f.write("def cloudpickle_decompress(data):\n    return cloudpickle.loads(data)\n")
        f.write(f"def decrypt_data(encoded_data, layers={layers}):\n")
        f.write("    for _ in range(layers):\n")
        f.write("        encoded_data = base64_decompress(encoded_data)\n")
        f.write("        encoded_data = lzma_decompress(encoded_data)\n")
        f.write("        encoded_data = zlib_decompress(encoded_data)\n")
        f.write("    return cloudpickle_decompress(encoded_data)\n")
        f.write("if __name__ == '__main__':\n")
        f.write(f"    encrypted_data = {repr(encrypted_code)}\n")
        f.write("    code = decrypt_data(encrypted_data)\n")
        f.write("    exec_globals = globals()\n")
        f.write("    exec(code, exec_globals)\n")
    return encrypted_file_name

def decrypt_encrypted_file(file_content, layers=10):
    """استخراج الكود الأصلي من ملف بايثون مشفر متعدد الطبقات"""
    try:
        encrypted_data_match = re.search(r"encrypted_data = (.*?)(?=\n)", file_content)
        if not encrypted_data_match:
            return None, "لم يتم العثور على بيانات مشفرة في الملف"
        layers_match = re.search(r"def decrypt_dataencoded_data, layers=(\d+)", file_content)
        file_layers = int(layers_match.group(1)) if layers_match else layers
        encrypted_data_str = encrypted_data_match.group(1)
        encrypted_data = ast.literal_eval(encrypted_data_str)
        decrypted_code = decrypt_data(encrypted_data, file_layers)
        return decrypted_code, None
    except Exception as e:
        return None, f"حدث خطأ أثناء فك التشفير: {str(e)}"

# =================================================================
#          2) تشفير/فك تشفير الأدوات المشهورة (طرق متعددة)
# =================================================================
def encode_file(method, filename):
    with open(filename, 'r', encoding="utf-8") as f:
        content = f.read().encode('utf-8')
    if method == 'base64':
        s3 = base64.b64encode(content)[::-1]
        return f"_ = lambda __ : __import__('base64').b64decode(__[::-1]);exec((_)({s3}))"
    elif method == 'lambda':
        s3 = repr(zlib.compress(content))
        return f"import zlib\nexec(zlib.decompress({s3}))"
    elif method == 'marshal':
        s3 = marshal.dumps(compile(content, 'module', 'exec'))
        return f"import marshal\nexec(marshal.loads({s3}))"
    elif method == 'zlib2':
        s3 = base64.b64encode(zlib.compress(marshal.dumps(compile(content, 'ru', 'exec'))))
        return f"import base64, zlib, marshal\nexec(marshal.loads(zlib.decompress(base64.b64decode({s3}))))"
    elif method == 'zlib_base16':
        s3 = base64.b16encode(zlib.compress(content))[::-1]
        return f"_ = lambda __ : __import__('zlib').decompress(__import__('base64').b16decode(__[::-1]));exec((_)({s3}))"
    elif method == 'base32_zlib':
        s3 = base64.b32encode(zlib.compress(content))[::-1]
        return f"_ = lambda __ : __import__('zlib').decompress(__import__('base64').b32decode(__[::-1]));exec((_)({s3}))"
    elif method == 'marshall_zlib_base16':
        s3 = base64.b16encode(zlib.compress(marshal.dumps(compile(content, 'module', 'exec'))))[::-1]
        return f"_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b16decode(__[::-1])));exec((_)({s3}))"
    elif method == 'marshall_zlib_base64':
        s3 = base64.b64encode(zlib.compress(marshal.dumps(compile(content, 'module', 'exec'))))[::-1]
        return f"_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__import__('base64').b64decode(__[::-1])));exec((_)({s3}))"
    elif method == 'marshal_zlib':
        s3 = zlib.compress(marshal.dumps(compile(content, 'module', 'exec')))[::-1]
        return f"_ = lambda __ : __import__('marshal').loads(__import__('zlib').decompress(__[::-1]));exec((_)({s3}))"

def decode_file(method, filename):
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    if method == "base64":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decoded_bytes = base64.b64decode(payload[::-1])
            return decoded_bytes.decode("utf-8")
        except Exception as e:
            return f"Error decoding base64: {e}"
    elif method == "lambda":
        try:
            part = text.split("exec(zlib.decompress(")[-1].split(")")[0].strip()
            payload = ast.literal_eval(part)
            decompressed = zlib.decompress(payload)
            return decompressed.decode("utf-8")
        except Exception as e:
            return f"Error decoding lambda: {e}"
    elif method == "marshal":
        try:
            part = text.split("exec(marshal.loads(")[-1].split(")")[0].strip()
            payload = ast.literal_eval(part)
            code_obj = marshal.loads(payload)
            output = io.StringIO()
            dis.dis(code_obj, file=output)
            return output.getvalue()
        except Exception as e:
            return f"Error decoding marshal: {e}"
    elif method == "zlib2":
        try:
            prefix = "exec(marshal.loads(zlib.decompress(base64.b64decode("
            suffix = "))))"
            part = text.split(prefix)[-1].split(suffix)[0].strip()
            payload = ast.literal_eval(part)
            decompressed = zlib.decompress(base64.b64decode(payload))
            code_obj = marshal.loads(decompressed)
            output = io.StringIO()
            dis.dis(code_obj, file=output)
            return output.getvalue()
        except Exception as e:
            return f"Error decoding zlib2: {e}"
    elif method == "zlib_base16":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decoded = base64.b16decode(payload[::-1])
            decompressed = zlib.decompress(decoded)
            return decompressed.decode("utf-8")
        except Exception as e:
            return f"Error decoding zlib_base16: {e}"
    elif method == "base32_zlib":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decoded = base64.b32decode(payload[::-1])
            decompressed = zlib.decompress(decoded)
            return decompressed.decode("utf-8")
        except Exception as e:
            return f"Error decoding base32_zlib: {e}"
    elif method == "marshall_zlib_base16":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decoded = base64.b16decode(payload[::-1])
            decompressed = zlib.decompress(decoded)
            code_obj = marshal.loads(decompressed)
            output = io.StringIO()
            dis.dis(code_obj, file=output)
            return output.getvalue()
        except Exception as e:
            return f"Error decoding marshall_zlib_base16: {e}"
    elif method == "marshall_zlib_base64":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decoded = base64.b64decode(payload[::-1])
            decompressed = zlib.decompress(decoded)
            code_obj = marshal.loads(decompressed)
            output = io.StringIO()
            dis.dis(code_obj, file=output)
            return output.getvalue()
        except Exception as e:
            return f"Error decoding marshall_zlib_base64: {e}"
    elif method == "marshal_zlib":
        try:
            part = text.split("exec((_)(")[-1].split("))")[0].strip()
            payload = ast.literal_eval(part)
            decompressed = zlib.decompress(payload[::-1])
            code_obj = marshal.loads(decompressed)
            output = io.StringIO()
            dis.dis(code_obj, file=output)
            return output.getvalue()
        except Exception as e:
            return f"Error decoding marshal_zlib: {e}"
    else:
        return "طريقة فك التشفير غير مدعومة."

def process_file_enc(message, method):
    """استقبال ملف ثم تشفيره بطريقة معينة (base64، lambda، marshal...)"""
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        file_name = f"{method}_{random.randint(1000,9999)}.py"
        with open(file_name, 'wb') as f:
            f.write(downloaded_file)
        encoded = encode_file(method, file_name)
        with open(file_name, 'w', encoding="utf-8") as f:
            f.write(encoded)
        bot.send_document(message.chat.id, open(file_name, 'rb'))
        os.remove(file_name)
    except Exception as e:
        bot.reply_to(message, f"حدث خطأ: {str(e)}")

def process_file_dec(message, method):
    """استقبال ملف مشفر ثم فك تشفيره بطريقة معينة (base64، lambda، marshal...)"""
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded = bot.download_file(file_info.file_path)
        file_name = f"{method}_{random.randint(1000,9999)}.py"
        with open(file_name, "wb") as f:
            f.write(downloaded)
        decoded = decode_file(method, file_name)
        out_name = f"decoded_{file_name}"
        with open(out_name, "w", encoding="utf-8") as f:
            f.write(decoded)
        bot.send_document(message.chat.id, open(out_name, "rb"))
        os.remove(file_name)
        os.remove(out_name)
    except Exception as e:
        bot.reply_to(message, f"حدث خطأ: {str(e)}")

# =================================================================
#        3) تشفير نينجا (Base64 تشفير وفك تشفير بسيط)
# =================================================================
def ninja_encrypt(file_content):
    """تشفير الملف بطريقة النينجا"""
    if isinstance(file_content, bytes):
        content = file_content
    else:
        content = file_content.encode('utf-8')
        
    encoded = base64.b64encode(content).decode()

    script = f"""
A = '.ninjapy'
import os, sys, base64 as B
C = '{encoded}'
try:
    with open(A, 'wb') as D:
        D.write(B.b64decode(C))
    os.system('python3 ' + A + ' ' + ' '.join(sys.argv[1:]))
except Exception as E:
    print(E)
finally:
    if os.path.exists(A):
        os.remove(A)
"""
    return script

def ninja_decrypt(file_content):
    """فك تشفير الملف المشفر بطريقة النينجا"""
    start_index = file_content.find("C = '") + len("C = '")
    end_index = file_content.find("'", start_index)
    if start_index == -1 or end_index == -1:
        return None, "لا يمكن العثور على بيانات التشفير في الملف."
    encoded_data = file_content[start_index:end_index]
    try:
        decoded_data = base64.b64decode(encoded_data.encode())
        return decoded_data, None
    except Exception as e:
        return None, f"حدث خطأ أثناء فك التشفير: {str(e)}"

# =================================================================
#        4) تشفير نينجا متقدم
# =================================================================
def ninja_encrypt_advanced(file_content):
    """تشفير الملف بطريقة النينجا المتقدمة"""
    try:
        if isinstance(file_content, bytes):
            try:
                script_content = file_content.decode("utf-8")
            except UnicodeDecodeError:
                return None, "ملف غير صالح"
        else:
            script_content = file_content
            
        original_b64 = base64.b64encode(script_content.encode("utf-8")).decode("utf-8")
        original_length = len(original_b64)

        min_size = 180 * 1024
        max_size = 800 * 1024

        if original_length < min_size:
            target_size = random.randint(min_size, max_size)
            filler_length = target_size - original_length
            filler = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", k=filler_length))
            padded_b64 = original_b64 + filler
        elif original_length < max_size:
            target_size = random.randint(original_length, max_size)
            filler_length = target_size - original_length
            filler = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", k=filler_length))
            padded_b64 = original_b64 + filler
        else:
            padded_b64 = original_b64  
            
        final_code = (
            "A='.ninjapy'\n"
            "import os,sys,base64 as B\n"
            f"L={original_length}\n"
            f"C='{padded_b64}'\n"
            "exec(B.b64decode(C[:L]))"
        )

        return final_code, None
    except Exception as e:
        return None, f"حدث خطأ أثناء التشفير: {str(e)}"

def ninja_decrypt_advanced(file_content):
    """فك تشفير الملف المشفر بطريقة النينجا المتقدمة"""
    try:
        length_match = re.search(r"L=(\d+)", file_content)
        if not length_match:
            return None, "لم يتم العثور على بيانات الطول في الملف"
        original_length = int(length_match.group(1))
        
        data_match = re.search(r"C='([^']*)'", file_content)
        if not data_match:
            return None, "لم يتم العثور على بيانات مشفرة في الملف"
        
        encoded_data = data_match.group(1)[:original_length]
        
        decoded_data = base64.b64decode(encoded_data.encode())
        return decoded_data, None
    except Exception as e:
        return None, f"حدث خطأ أثناء فك التشفير: {str(e)}"

# =================================================================
#     5) تشفير XOR
# =================================================================
def generate_var():
    return ''.join(random.choices(string.ascii_letters, k=8))

def xor_data(data, key):
    return bytes([b ^ key for b in data])

def xor_encrypt(file_content):
    """تشفير الملف باستخدام XOR مع marshal و zlib"""
    if isinstance(file_content, bytes):
        try:
            code = file_content.decode('utf-8')
        except UnicodeDecodeError:
            return "ملف غير صالح"
    else:
        code = file_content

    marshaled = marshal.dumps(compile(code, "<obfuscated>", "exec"))
    xor_key = random.randint(1, 255)
    xored = xor_data(marshaled, xor_key)
    compressed = zlib.compress(xored)
    b64_encoded = base64.b64encode(compressed).decode()

    v = [generate_var() for _ in range(20)]

    payload = f"""
import base64 as {v[0]}, zlib as {v[1]}, marshal as {v[2]}, types as {v[19]}, sys as {v[16]}, os as {v[17]}, platform as {v[18]}
def {v[3]}(): {v[4]} = {v[17]}.getpid(); {v[5]} = {v[16]}.gettrace(); {v[6]} = {v[18]}.system(); return {v[5]} or {v[6]} == 'QEMU'
if {v[3]}(): {v[16]}.exit()
{v[7]} = '{b64_encoded}'
{v[8]} = {v[0]}.b64decode({v[7]})
{v[9]} = {v[1]}.decompress({v[8]})
{v[10]} = {xor_key}
{v[11]} = bytes([b ^ {v[10]} for b in {v[9]}])
def {v[12]}(): return {random.randint(10, 99)}
def {v[13]}(): return [{random.randint(1, 5)} for _ in range(3)]
{v[19]}.FunctionType({v[2]}.loads({v[11]}), globals())()
"""
    return payload

# =================================================================
#     6) تشفير ديفل
# =================================================================
def devil_encrypt(file_content):
    """تشفير الملف بطريقة ديفل"""
    try:
        if isinstance(file_content, bytes):
            content = file_content
        else:
            content = file_content.encode('utf-8')
        
        encrypted_content = base64.b64encode(content)
        G = '.Devil'
        
        encrypted_code = f'''import os as D, sys as S
from base64 import b64decode as N
G, C = '{G}', {encrypted_content}
try:  
    open(G,'wb').write(N(C))  
    D.system(f'python3 {{G}} {{" ".join(S.argv[1:])}}')  
finally:  
    D.remove(G) if D.path.exists(G) else 0
'''
        return encrypted_code, None
    except Exception as e:
        return None, f"حدث خطأ أثناء تشفير ديفل: {str(e)}"

def devil_decrypt(file_content):
    """فك تشفير الملف المشفر بطريقة ديفل"""
    try:
        # استخراج البيانات المشفرة من الكود
        start_index = file_content.find("C = ") + len("C = ")
        end_index = file_content.find("\n", start_index)
        if start_index == -1 or end_index == -1:
            return None, "لا يمكن العثور على بيانات التشفير في الملف."
        
        encrypted_data_str = file_content[start_index:end_index].strip()
        encrypted_data = ast.literal_eval(encrypted_data_str)
        
        # فك التشفير
        decoded_data = base64.b64decode(encrypted_data)
        return decoded_data, None
    except Exception as e:
        return None, f"حدث خطأ أثناء فك تشفير ديفل: {str(e)}"

# =================================================================
#     7) فك الوقت
# =================================================================
def bypass_time(file_content):
    """إضافة كود فك الوقت إلى الملف"""
    try:
        if isinstance(file_content, bytes):
            content = file_content.decode('utf-8')
        else:
            content = file_content
            
        # إضافة كود فك الوقت في بداية الملف
        modified_content = TIME_BYPASS_CODE + "\n" + content
        return modified_content, None
    except Exception as e:
        return None, f"حدث خطأ أثناء إضافة كود فك الوقت: {str(e)}"

# =================================================================
#                  إنشاء البوت مع القائمة المبسطة
# =================================================================
@bot.message_handler(commands=['start'])
def start(message):
    menu_markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🔐 تشفير ملف")
    btn2 = types.KeyboardButton("🔓 فك تشفير ملف")
    btn3 = types.KeyboardButton("⏰ فك الوقت")
    menu_markup.add(btn1, btn2, btn3)
    
    welcome_text = "مرحباً بك في بوت L9IRCH التشفير والفك\nاختر من القائمة أدناه العملية المطلوبة."
    bot.send_message(message.chat.id, welcome_text, reply_markup=menu_markup)
    
    if message.chat.id in user_mode:
        user_mode.pop(message.chat.id)

@bot.message_handler(func=lambda msg: msg.text == "🔐 تشفير ملف")
def encrypt_menu(message):
    markup = types.InlineKeyboardMarkup()
    btn_multi = types.InlineKeyboardButton("تشفير متعدد الطبقات", callback_data="enc_multi")
    btn_common = types.InlineKeyboardButton("تشفير الأدوات المشهورة", callback_data="enc_common")
    btn_ninja = types.InlineKeyboardButton("تشفير النينجا", callback_data="enc_ninja")
    btn_adv_ninja = types.InlineKeyboardButton("تشفير النينجا المتقدم", callback_data="enc_adv_ninja")
    btn_xor = types.InlineKeyboardButton("تشفير XOR", callback_data="enc_xor")
    btn_devil = types.InlineKeyboardButton("👹 تشفير ديفل", callback_data="enc_devil")
    markup.add(btn_multi)
    markup.add(btn_common)
    markup.add(btn_ninja)
    markup.add(btn_adv_ninja)
    markup.add(btn_xor)
    markup.add(btn_devil)
    bot.send_message(message.chat.id, "اختر نوع التشفير:", reply_markup=markup)

@bot.message_handler(func=lambda msg: msg.text == "🔓 فك تشفير ملف")
def decrypt_menu(message):
    markup = types.InlineKeyboardMarkup()
    btn_multi = types.InlineKeyboardButton("فك تشفير متعدد الطبقات", callback_data="dec_multi")
    btn_common = types.InlineKeyboardButton("فك تشفير الأدوات المشهورة", callback_data="dec_common")
    btn_ninja = types.InlineKeyboardButton("فك تشفير النينجا", callback_data="dec_ninja")
    btn_adv_ninja = types.InlineKeyboardButton("فك تشفير النينجا المتقدم", callback_data="dec_adv_ninja")
    btn_devil = types.InlineKeyboardButton("👹 فك تشفير ديفل", callback_data="dec_devil")
    markup.add(btn_multi)
    markup.add(btn_common)
    markup.add(btn_ninja)
    markup.add(btn_adv_ninja)
    markup.add(btn_devil)
    bot.send_message(message.chat.id, "اختر نوع فك التشفير:", reply_markup=markup)

@bot.message_handler(func=lambda msg: msg.text == "⏰ فك الوقت")
def time_bypass_menu(message):
    user_mode[message.chat.id] = {"mode": "time_bypass"}
    bot.send_message(message.chat.id, "أرسل ملف البايثون (.py) الذي تريد فك وقته.")

@bot.callback_query_handler(func=lambda call: call.data in ["enc_multi", "enc_common", "dec_multi", "dec_common", "enc_ninja", "dec_ninja", "enc_adv_ninja", "dec_adv_ninja", "enc_xor", "enc_devil", "dec_devil"])
def mode_callback(call):
    chat_id = call.message.chat.id
    if call.data == "enc_multi":
        user_mode[chat_id] = {"mode": "multi_enc"}
        markup = create_layers_keyboard()
        bot.send_message(chat_id, "اختر عدد طبقات التشفير:", reply_markup=markup)
    elif call.data == "enc_common":
        user_mode[chat_id] = {"mode": "common_enc"}
        show_common_enc_methods(chat_id)
    elif call.data == "dec_multi":
        user_mode[chat_id] = {"mode": "multi_dec"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) المشفر بعدة طبقات.")
    elif call.data == "dec_common":
        user_mode[chat_id] = {"mode": "common_dec"}
        show_common_dec_methods(chat_id)
    elif call.data == "enc_ninja":
        user_mode[chat_id] = {"mode": "ninja_enc"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) الذي تريد تشفيره بطريقة النينجا.")
    elif call.data == "dec_ninja":
        user_mode[chat_id] = {"mode": "ninja_dec"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) المشفر بطريقة النينجا.")
    elif call.data == "enc_adv_ninja":
        user_mode[chat_id] = {"mode": "adv_ninja_enc"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) الذي تريد تشفيره بطريقة النينجا المتقدمة.")
    elif call.data == "dec_adv_ninja":
        user_mode[chat_id] = {"mode": "adv_ninja_dec"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) المشفر بطريقة النينجا المتقدمة.")
    elif call.data == "enc_xor":
        user_mode[chat_id] = {"mode": "xor_enc"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) الذي تريد تشفيره بطريقة XOR متقدمة.")
    elif call.data == "enc_devil":
        user_mode[chat_id] = {"mode": "devil_enc"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) الذي تريد تشفيره بطريقة ديفل.")
    elif call.data == "dec_devil":
        user_mode[chat_id] = {"mode": "devil_dec"}
        bot.send_message(chat_id, "أرسل ملف البايثون (.py) المشفر بطريقة ديفل.")

def show_common_enc_methods(chat_id):
    """عرض طرق التشفير للأدوات المشهورة"""
    markup = types.InlineKeyboardMarkup()
    methods = [
        ("marshal", "enc_marshal"),
        ("base64", "enc_base64"),
        ("lambda", "enc_lambda"),
        ("zlib2", "enc_zlib2"),
        ("zlib_base16", "enc_zlib_base16"),
        ("base32_zlib", "enc_base32_zlib"),
        ("marshall_zlib_base16", "enc_marshall_zlib_base16"),
        ("marshall_zlib_base64", "enc_marshall_zlib_base64"),
        ("marshal_zlib", "enc_marshal_zlib")
    ]
    
    for method_name, callback_data in methods:
        btn = types.InlineKeyboardButton(method_name, callback_data=callback_data)
        markup.add(btn)
    
    bot.send_message(chat_id, "اختر طريقة التشفير:", reply_markup=markup)

def show_common_dec_methods(chat_id):
    """عرض طرق فك التشفير للأدوات المشهورة"""
    markup = types.InlineKeyboardMarkup()
    methods = [
        ("marshal", "dec_marshal"),
        ("base64", "dec_base64"),
        ("lambda", "dec_lambda"),
        ("zlib2", "dec_zlib2"),
        ("zlib_base16", "dec_zlib_base16"),
        ("base32_zlib", "dec_base32_zlib"),
        ("marshall_zlib_base16", "dec_marshall_zlib_base16"),
        ("marshall_zlib_base64", "dec_marshall_zlib_base64"),
        ("marshal_zlib", "dec_marshal_zlib")
    ]
    
    for method_name, callback_data in methods:
        btn = types.InlineKeyboardButton(method_name, callback_data=callback_data)
        markup.add(btn)
    
    bot.send_message(chat_id, "اختر طريقة فك التشفير:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith(("enc_", "dec_")) and call.data not in ["enc_multi", "enc_common", "dec_multi", "dec_common", "enc_ninja", "dec_ninja", "enc_adv_ninja", "dec_adv_ninja", "enc_xor", "enc_devil", "dec_devil"])
def common_enc_dec_callback(call):
    """معالج لأزرار طرق التشفير وفك التشفير الشائعة"""
    chat_id = call.message.chat.id
    method = call.data[4:]
    
    if chat_id not in user_mode:
        user_mode[chat_id] = {}
    
    if call.data.startswith("enc_"):
        user_mode[chat_id]["mode"] = "common_enc"
        user_mode[chat_id]["method"] = method
        bot.send_message(chat_id, f"تم اختيار طريقة التشفير: {method}. الآن أرسل ملف البايثون (.py) الذي تريد تشفيره.")
    elif call.data.startswith("dec_"):
        user_mode[chat_id]["mode"] = "common_dec"
        user_mode[chat_id]["method"] = method
        bot.send_message(chat_id, f"تم اختيار طريقة فك التشفير: {method}. الآن أرسل ملف البايثون (.py) المشفر الذي تريد فك تشفيره.")

def create_layers_keyboard():
    """إنشاء لوحة المفاتيح لاختيار عدد طبقات التشفير"""
    markup = types.InlineKeyboardMarkup()
    
    layers = [
        10, 20, 30, 40, 50, 60, 70, 80, 90, 100,
        150, 200, 250, 300, 350, 400, 450, 500,
        600, 700, 800, 900, 1000
    ]
    
    important_layers = [10, 50, 100, 500, 1000]
    important_row = []
    for layer in important_layers:
        important_row.append(types.InlineKeyboardButton(f"⭐️ {layer} ⭐️", callback_data=f"layer_{layer}"))
    markup.row(*important_row)
    
    row = []
    for i, layer in enumerate(layers):
        row.append(types.InlineKeyboardButton(f"{layer}", callback_data=f"layer_{layer}"))
        if len(row) == 5 or i == len(layers) - 1:
            markup.add(*row)
            row = []
    
    custom_buttons = []
    custom_buttons.append(types.InlineKeyboardButton("طبقة مخصصة", callback_data="custom_layer"))
    markup.row(*custom_buttons)
    
    return markup

@bot.callback_query_handler(func=lambda call: call.data.startswith("layer_") or call.data == "custom_layer")
def handle_layer_selection(call):
    """معالج اختيار عدد طبقات التشفير"""
    chat_id = call.message.chat.id
    
    if call.data == "custom_layer":
        user_mode[chat_id]["awaiting_custom_layer"] = True
        bot.send_message(chat_id, "أدخل عدد الطبقات المخصص (10-1000):")
        return
    
    layers = int(call.data.split("_")[1])
    user_mode[chat_id]["layers"] = layers
    bot.send_message(chat_id, f"تم اختيار {layers} طبقة. الآن أرسل ملف البايثون (.py) الذي تريد تشفيره.")

@bot.message_handler(func=lambda msg: True)
def fallback(message):
    """معالج الرسائل غير المعروفة"""
    bot.reply_to(message, "يرجى اختيار أحد الخيارات من القائمة. اضغط /start للعودة للقائمة الرئيسية.")

# =================================================================
#                  معالج استقبال الملفات
# =================================================================
@bot.message_handler(content_types=['document'])
def handle_document(message):
    chat_id = message.chat.id
    if chat_id not in user_mode:
        bot.send_message(chat_id, "يرجى اختيار نوع العملية أولاً (تشفير أو فك تشفير أو فك الوقت)")
        return
    
    if not message.document.file_name.endswith('.py'):
        bot.send_message(chat_id, "يرجى إرسال ملف بايثون بامتداد .py فقط")
        return
    
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        temp_file_name = f"temp_{random.randint(1000, 9999)}.py"
        with open(temp_file_name, "wb") as f:
            f.write(downloaded_file)
        
        mode = user_mode[chat_id]["mode"]
        
        try:
            # 1. تشفير متعدد الطبقات
            if mode == "multi_enc":
                layers = user_mode[chat_id].get("layers", 10)
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    code = f.read()
                encrypted_file = create_encrypted_file(layers, code)
                bot.send_document(chat_id, open(encrypted_file, "rb"), 
                                caption=f"تم التشفير بنجاح بـ {layers} طبقة")
                os.remove(encrypted_file)
            
            # 2. فك تشفير متعدد الطبقات
            elif mode == "multi_dec":
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    content = f.read()
                decrypted_code, error = decrypt_encrypted_file(content)
                if error:
                    bot.send_message(chat_id, f"خطأ في فك التشفير: {error}")
                else:
                    decrypted_file = f"decrypted_{random.randint(1000, 9999)}.py"
                    with open(decrypted_file, "w", encoding="utf-8") as f:
                        f.write(decrypted_code)
                    bot.send_document(chat_id, open(decrypted_file, "rb"), 
                                    caption="تم فك التشفير بنجاح")
                    os.remove(decrypted_file)
            
            # 3. تشفير الطرق الشائعة
            elif mode == "common_enc":
                method = user_mode[chat_id].get("method")
                if not method:
                    bot.send_message(chat_id, "يرجى تحديد طريقة التشفير أولاً")
                    return
                process_file_enc(message, method)
                
            # 4. فك تشفير الطرق الشائعة
            elif mode == "common_dec":
                method = user_mode[chat_id].get("method")
                if not method:
                    bot.send_message(chat_id, "يرجى تحديد طريقة فك التشفير أولاً")
                    return
                process_file_dec(message, method)
                
            # 5. تشفير النينجا
            elif mode == "ninja_enc":
                with open(temp_file_name, "rb") as f:
                    file_content = f.read()
                encrypted_script = ninja_encrypt(file_content)
                encrypted_file = f"ninja_enc_{random.randint(1000, 9999)}.py"
                with open(encrypted_file, "w", encoding="utf-8") as f:
                    f.write(encrypted_script)
                bot.send_document(chat_id, open(encrypted_file, "rb"), 
                                caption="تم تشفير الملف بنجاح بطريقة النينجا")
                os.remove(encrypted_file)
                
            # 6. فك تشفير النينجا
            elif mode == "ninja_dec":
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    file_content = f.read()
                decoded_data, error = ninja_decrypt(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في فك التشفير: {error}")
                else:
                    decrypted_file = f"ninja_dec_{random.randint(1000, 9999)}.py"
                    with open(decrypted_file, "wb") as f:
                        f.write(decoded_data)
                    bot.send_document(chat_id, open(decrypted_file, "rb"), 
                                    caption="تم فك تشفير الملف بنجاح بطريقة النينجا")
                    os.remove(decrypted_file)
                    
            # 7. تشفير النينجا المتقدم
            elif mode == "adv_ninja_enc":
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    file_content = f.read()
                encrypted_script, error = ninja_encrypt_advanced(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في التشفير: {error}")
                else:
                    encrypted_file = f"adv_ninja_enc_{random.randint(1000, 9999)}.py"
                    with open(encrypted_file, "w", encoding="utf-8") as f:
                        f.write(encrypted_script)
                    bot.send_document(chat_id, open(encrypted_file, "rb"), 
                                    caption="تم تشفير الملف بنجاح بطريقة النينجا المتقدمة")
                    os.remove(encrypted_file)
                    
            # 8. فك تشفير النينجا المتقدم
            elif mode == "adv_ninja_dec":
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    file_content = f.read()
                decoded_data, error = ninja_decrypt_advanced(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في فك التشفير: {error}")
                else:
                    decrypted_file = f"adv_ninja_dec_{random.randint(1000, 9999)}.py"
                    with open(decrypted_file, "wb") as f:
                        f.write(decoded_data)
                    bot.send_document(chat_id, open(decrypted_file, "rb"), 
                                    caption="تم فك تشفير الملف بنجاح بطريقة النينجا المتقدمة")
                    os.remove(decrypted_file)
                
            # 9. تشفير XOR المتقدم
            elif mode == "xor_enc":
                with open(temp_file_name, "rb") as f:
                    file_content = f.read()
                encrypted_script = xor_encrypt(file_content)
                encrypted_file = f"xor_enc_{random.randint(1000, 9999)}.py"
                with open(encrypted_file, "w", encoding="utf-8") as f:
                    f.write(encrypted_script)
                bot.send_document(chat_id, open(encrypted_file, "rb"), 
                                caption="تم تشفير الملف بنجاح بطريقة XOR المتقدمة")
                os.remove(encrypted_file)
            
            # 10. تشفير ديفل
            elif mode == "devil_enc":
                with open(temp_file_name, "rb") as f:
                    file_content = f.read()
                encrypted_script, error = devil_encrypt(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في التشفير: {error}")
                else:
                    encrypted_file = f"devil_enc_{random.randint(1000, 9999)}.py"
                    with open(encrypted_file, "w", encoding="utf-8") as f:
                        f.write(encrypted_script)
                    bot.send_document(chat_id, open(encrypted_file, "rb"), 
                                    caption="تم تشفير الملف بنجاح بطريقة ديفل 👹")
                    os.remove(encrypted_file)
            
            # 11. فك تشفير ديفل
            elif mode == "devil_dec":
                with open(temp_file_name, "r", encoding="utf-8") as f:
                    file_content = f.read()
                decoded_data, error = devil_decrypt(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في فك التشفير: {error}")
                else:
                    decrypted_file = f"devil_dec_{random.randint(1000, 9999)}.py"
                    with open(decrypted_file, "wb") as f:
                        f.write(decoded_data)
                    bot.send_document(chat_id, open(decrypted_file, "rb"), 
                                    caption="تم فك تشفير الملف بنجاح بطريقة ديفل 👹")
                    os.remove(decrypted_file)
            
            # 12. فك الوقت
            elif mode == "time_bypass":
                with open(temp_file_name, "rb") as f:
                    file_content = f.read()
                modified_content, error = bypass_time(file_content)
                if error:
                    bot.send_message(chat_id, f"خطأ في فك الوقت: {error}")
                else:
                    time_bypass_file = f"time_bypass_{random.randint(1000, 9999)}.py"
                    with open(time_bypass_file, "w", encoding="utf-8") as f:
                        f.write(modified_content)
                    bot.send_document(chat_id, open(time_bypass_file, "rb"), 
                                    caption="تم فك الوقت بنجاح")
                    os.remove(time_bypass_file)
            
            else:
                bot.send_message(chat_id, "نوع العملية غير معروف. الرجاء المحاولة مرة أخرى.")
                
        except Exception as e:
            bot.send_message(chat_id, f"حدث خطأ أثناء معالجة الملف: {str(e)}")
            
        finally:
            if os.path.exists(temp_file_name):
                os.remove(temp_file_name)
            
            user_mode.pop(chat_id, None)
    
    except Exception as e:
        bot.send_message(chat_id, f"حدث خطأ عام: {str(e)}")

@bot.message_handler(commands=['cancel'])
def cancel_command(message):
    chat_id = message.chat.id
    if chat_id in user_mode:
        user_mode.pop(chat_id)
    bot.send_message(chat_id, "تم إلغاء العملية الحالية. اضغط /start للعودة للقائمة الرئيسية.")

# =================================================================
#                     بدء تشغيل البوت
# =================================================================
if __name__ == "__main__":
    print("8761993958:AAHOkYGzdLgc9qmFalw4pkRvHHz4DWGhbZc")
    bot.infinity_polling(timeout=10, long_polling_timeout=5)
