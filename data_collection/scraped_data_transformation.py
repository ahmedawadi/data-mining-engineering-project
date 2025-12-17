import pandas as pd

data = [
    {
        "review": "could not use it, as I was changing systems, and need something that was compatible with the system I chose. I found out later that this phone should have worked with any system I chose.",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "negative",
        "issue_type": "product_quality",  # Complains about compatibility
    },
    {
        "review": "I used a phone case that I liked, and it looked great",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "It works great, I can hear and now I am ready to go on my trip with my Mom.This entire experience was a lot of research and I am so glad I bought from Amazon, and picked the seller I did.",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "The camera was pleasantly surprised, and the battery lasted a long time",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "I bought a few weeks ago. The phone did not have any problem is completely new with no issues.",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "worked great. Love them. Low cost",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "For starters; the price on these phones is great. Between having the reassurance of Amazon buyer protection, and the benefit of knowing the device has been tested for performance, it's well worth it.",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "This phone looks so good in my favorite case.",
        "product_name": '15 ProMAX 5G Phone 12+512GB Unlocked Cell Phone,Smartphone 6.85" HD Screen Unlocked Phones,Battery 7000mAh Android 13,/Face ID/Fingerprint Unlock/Dual SIM/GPS (Blue)',
        "product_price": 199.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "Performance:The Intel Core i7-13650HX and NVIDIA GeForce RTX 4060 combo is a beast! Every game I've tested so far runs smoothly at high settings. The 16GB DDR5 RAM ensures multitasking is a breeze, whether I'm gaming, streaming, or working on video edits.Display:The 16-inch, 16:10 FHD display with a 165Hz refresh rate is a game-changer. The visuals are buttery smooth, vibrant, and crisp. It's perfect for fast-paced games where every millisecond counts.Build and Design:The laptop feels premium and sturdy. The cooling system is excellent, keeping the machine cool even during intense gaming sessions. The RGB lighting on the keyboard adds a stylish touch.Value for Money:For its price, this laptop packs incredible features that cater to gamers and content creators alike.",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "The ASUS ROG Strix G16 is an absolute powerhouse and a dream machine for gamers and creators alike.Equipped with top-tier hardware, this laptop handles everything I throw at it effortlessly. Gaming is buttery smooth even with maxed-out settings, and multitasking is seamless thanks to the powerful processor and ample RAM.The 16-inch screen with its high refresh rate is stunning. The colors are vibrant, the details are sharp, and the fluidity makes fast-paced games feel immersive and responsive.Sleek, modern, and undeniably ROG. The RGB keyboard is customizable and adds a premium feel, while the cooling system is highly effective and keeps the laptop running optimally even during long sessions.For a gaming laptop, the Strix G16 strikes a great balance between performance and portability. It's lightweight enough to carry around without sacrificing the power you'd expect from a desktop replacement.While gaming laptops are known for short battery lives, the G16 pleasantly surprised me with its efficiency during non-gaming tasks.For the specs and performance this machine offers, it's worth every penny. It's an investment that will serve well for years to come.Whether you're gaming, streaming, or editing, the ASUS ROG Strix G16 is a beast. Highly recommended to anyone looking for a reliable, high-performance laptop!",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "It's a good laptop.My first time buying from ROG and I'd say it has been a good buy.The laptop runs everything I throw at it well. I stream edit and work from this computer.The battery is not great during gaming of course. But for mild tasks like note taking surfing the web etc. It does great and is plenty for me during my classes at college.It can get hot while gaming but I always have a little stand for it when I game.The fans and the system it advertises does alot better then I expected and overall is cooler then most laptops I see.Also it looks nice.",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "neutral",  # Mixed review
        "issue_type": "none",
    },
    {
        "review": "I am writing this review to get an extension from ASUS for my laptop warranty but don't let that think you are fooled because of what I am about to write... everything is truthful and here to help you!First... I had an Alienware laptop before and it was just SO LOUD. And hot. I decided to look for a new laptop within my budget and crossed my fingers that it would actually be good. Well... this computer blew me away with everything I had expected from it. First, it is very lightweight but has a nice, smooth finish to it that feels very durable. The graphics are absolutely incredible and the sound is great. I will definitely like using this laptop whether it be just playing games, watching videos, or writing some poetry! It has all my needs covered. It is also SO QUIET. I am almost in shock at the difference this was compared to the Alienware that was just so much more expensive. The battery life is much better as well. I love the lighting on the keyboard, it just goes with my personality. It's quick, easy to personalize, I really am happy that I bought this computer and not something else. The keyboard is also so much quieter. I won't be waking anyone up while I am up late at night messing around online! I highly recommend this... your money won't be wasted. Good luck and have fun!",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "Vengo de una Asus TUF A15 Ryzen 7 con una RTX 3050/16GB de RAM. Esta Rog G16 i7 RTX4060/16 GB RAM la supera por bastante.La laptop me llego en perfectas condiciones, sin backlight bleeding ni problemas en la tarjeta grafica. Tampoco el famoso 'coil whine'.La pantalla representa mucho mejor el color y da un poco más brillo que una laptop gamer de gama baja. Bocinas decentes con cierto bass a mi parecer, unas dos rayitas más de volumen y es perfecta.La sensación del teclado y la construcción general de esta laptop es superior a lo común.Juegos AAA me los corre excelente. Entre 40fps(high/ultra) a 80fps(medium). En donde se vuelven notables los ventiladores pero tienen un sonido que a mi parecer es acostumbrable.En tareas básicas en Adobe e internet es realmente silenciosa y no se calienta.En cuanto a programas de renderizado como referencia de una RTX3050 mobile me tardaban 15 seg por renders, Esta RTX4060 me tarda no más de 6 seg. (Renderizo mobiliario urbano)En cuanto a la entrega tengo la teoría que me la abrió la aduana porque la caja venía con el sello cortado pero todo bien.Es un poco más pesada que una laptop gamer básica, me he adaptado bien, sin embargo es algo que notarás.Update: La laptop no ha presentado mayor problema. Sin embargo después de unos meses de transportandola ya me presentó backlight bleeding ligero. Lo considero normal dado el uso que le doy. Mi recomendación es que la transporten con cuidado.",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "neutral",  # Mostly positive but mentions minor issues
        "issue_type": "none",
    },
    {
        "review": "The laptop performs well, with about 4 months of usage and it is still rock solid.",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "Great item for gaming, delivery fast",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
    {
        "review": "2 yıldır aktif şekilde kullanıyorum.Kargosu sağlam geldi.Ürün zaten şahane.Bütün oyunları en kötü ihtimalle yüksek ayarlarda rahatça oynayabiliyorsunuz.Render için bilgi veremeyeceğim çünkü kullanmıyorum.Asla ısınmasıyla ilgili bir sorun yaşamadım asus ekibi inanılmaz bir şekilde çözmüş diyebilirim.Tek sorunu el koyma yerinde touchpadin yanında ufak bi aşınma meydana geldi.Kasası rek verdi onun dışında cayır cayır çalışıyor.Orta segment bir laptop arayışındaysanız ve amacınız oyun oynamaksa bu cihaz sizi üzmeyecektir.",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "neutral",  # Mostly positive but mentions minor wear
        "issue_type": "none",
    },
    {
        "review": "I purchased this laptop from this seller, and i am extremely satisfied. The device arrived promptly, well-packaged, and in perfect condition with the seal intact. I contacted the seller to confirm the product authenticity and they were very polite, kind, helpful, and attention to details. I would highly recommend this seller and would gladly shop with them again in the future .",
        "product_name": "ASUS ROG Strix G16 Gaming Laptop, 165Hz Display, NVIDIA® GeForce RTX™ 4060, Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe Gen4 SSD, Wi-Fi 6E, Windows 11, G614JV-AS74",
        "product_price": 1327.0,
        "product_category": "undefined",
        "customer_location": "undefined",
        "sentiment": "positive",
        "issue_type": "none",
    },
]

# Step 2: Convert new data to a DataFrame
new_df = pd.DataFrame(data)

# Step 3: Check if the CSV already exists
file_path = "ecommerce_reviews_enhanced.csv"

existing_df = pd.read_csv("../data/ecommerce_reviews.csv")
combined_df = pd.concat([existing_df, new_df], ignore_index=True)

# Step 4: Save the updated data back to the CSV
combined_df.to_csv("../data/ecommerce_reviews.csv", index=False)
print(f"Data successfully saved to {file_path}")
