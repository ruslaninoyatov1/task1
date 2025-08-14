# IELTS Mock Imtihoni Mini Platformasi

Ushbu loyiha oddiy web ilova bo'lib, IELTS imtihonlariga tayyorgarlik ko'rish uchun mo'ljallangan. Loyiha Python Flask backend va HTML/CSS/JavaScript frontend dan tashkil topgan.

## Loyihaning Afzalliklari

- **Administrator paneli**: Imtihon savollarini boshqarish (qo'shish, o'zgartirish, o'chirish)
- **Foydalanuvchi interfeysi**: IELTS imtihonini o'tkazish uchun foydalanish qulay interfeys
- **Avtomatik baholash**: Imtihon natijalarini avtomatik hisoblash va ko'rsatish
- **Vaqt nazorati**: Har bir imtihon uchun 10 daqiqalik taymer
- **Tasodifiy tartib**: Har bir imtihonda savollar tasodifiy tartibda chiqadi

## Foydalanilgan Texnologiyalar

- **Backend**: Python, Flask, SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Ma'lumotlar bazasi**: SQLite

## Loyiha Tuzilmasi

```
ielts-mock-exam-platform/
├── app.py              # Asosiy Flask ilovasi
├── requirements.txt    # Python kutubxonalari
├── README.md           # Ushbu fayl
├── start.sh            # Ilovani ishga tushirish skripti
└── static/             # Frontend fayllari
    ├── index.html      # Asosiy HTML fayl
    ├── style.css       # Uslublar fayli
    └── script.js       # JavaScript funksiyalari
```

## O'rnatish va Ishga Tushirish

### 1. Kerakli dasturiy ta'minotlarni o'rnating

Avval quyidagi dasturlar kompyuteringizda o'rnatilganligini tekshiring:
- Python 3.6 yoki undan yuqori versiya
- pip (Python paket menejeri)

### 2. Virtual muhit yaratish (tavsiya etiladi)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac uchun
# Windows uchun: venv\Scripts\activate
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Ilovani ishga tushirish

Loyihani ishga tushirishning ikkita usuli mavjud:

**1-usul - To'g'ridan-to'g'ri buyruq orqali:**
```bash
python app.py
```

**2-usul - Skript orqali:**
```bash
./start.sh
```

### 5. Ilovaga kirish

Brauzeringizda quyidagi manzilga kiring:
```
http://localhost:5000
```

## Foydalanish Qo'llanmasi

### Administrator Paneli (Savollarni boshqarish)

Administrator savollar ustida to'liq nazoratga ega:

1. **Yangi savol qo'shish**
2. **Mavjud savollarni ko'rish**
3. **Savollarni tahrirlash**
4. **Savollarni o'chirish**

Administrator API orqali ishlaydi. Buning uchun Postman dasturidan yoki curl buyruqlaridan foydalanishingiz mumkin.

**Yangi savol qo'shish misoli:**
```bash
curl -X POST http://localhost:5000/api/questions \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Insonlar tabiatni muhofaza qilish uchun nima qilishlari kerak?",
    "option_a": "Ko'proq avtomobilda harakat qilish",
    "option_b": "Energiya tejash va qayta ishlatish",
    "option_c": "Ko'proq plastik ishlatish",
    "option_d": "Daraxtlarni kesish",
    "correct_answer": "b"
  }'
```

### Foydalanuvchi Interfeysi (Imtihon o'tkazish)

Oddiy foydalanuvchilar uchun imtihon o'tkazish jarayoni juda oddiy:

1. Brauzerda `http://localhost:5000` manziliga kiring
2. "Imtihonni boshlash" tugmasini bosing
3. Savollarga javob bering
4. 10 daqiqalik vaqt tugagach, imtihon avtomatik yakunlanadi
5. Natijalaringizni ko'ring

## API Endpointlari

### Administrator uchun API

#### Yangi savol qo'shish
- **URL**: `/api/questions`
- **Metod**: `POST`
- **Ma'lumotlar formati**:
  ```json
  {
    "text": "Savol matni",
    "option_a": "Birinchi variant",
    "option_b": "Ikkinchi variant",
    "option_c": "Uchinchi variant",
    "option_d": "To'rtinchi variant",
    "correct_answer": "a"  // 'a', 'b', 'c', yoki 'd' bo'lishi kerak
  }
  ```

#### Barcha savollarni olish
- **URL**: `/api/questions`
- **Metod**: `GET`

#### Muayyan savolni olish
- **URL**: `/api/questions/:id`
- **Metod**: `GET`

#### Savolni yangilash
- **URL**: `/api/questions/:id`
- **Metod**: `PUT`

#### Savolni o'chirish
- **URL**: `/api/questions/:id`
- **Metod**: `DELETE`

### Foydalanuvchi uchun API

#### Imtihon savollarini olish
- **URL**: `/api/exam/questions`
- **Metod**: `GET`

#### Imtihon javoblarini yuborish
- **URL**: `/api/exam/submit`
- **Metod**: `POST`
- **Ma'lumotlar formati**:
  ```json
  {
    "answers": {
      "1": "a",
      "2": "b",
      "3": "c"
    }
  }
  ```

## Ma'lumotlar Bazasi

Ilova ma'lumotlarni saqlash uchun SQLite dan foydalanadi. `ielts_exam.db` fayli ilova birinchi marta ishga tushganda avtomatik yaratiladi.

## Muammolar va Yechimlar

### Port band bo'lsa:
Agar `Port 5000 is in use` xatoligi chiqsa:
1. Terminalda quyidagi buyruqni bajaring:
   ```bash
   lsof -i :5000
   ```
2. Chiqqan PID raqamlarni o'ldiring:
   ```bash
   kill [PID_raqam]
   ```

### Virtual muhit faollashtirilmagan bo'lsa:
Quyidagi buyruq bilan virtual muhitni faollashtiring:
```bash
source venv/bin/activate
```

## Loyihani Rivojlantirish

Agar siz loyihaga o'z hissangizni qo'shmoqchi bo'lsangiz:

1. Repositoryni fork qiling
2. Yangi branch yarating
3. O'zgarishlaringizni qiling
4. Commit qiling
5. Push qiling
6. Pull Request yuboring

## Bog'lanish

Savollar va takliflar uchun: [Sizning email manzilingiz]

## Litsenziya

Ushbu loyiha MIT litsenziyasi ostida tarqatiladi.