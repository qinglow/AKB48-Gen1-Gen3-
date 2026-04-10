from db import get_db

def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS member (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            name_jp TEXT,
            team TEXT NOT NULL,
            generation INTEGER NOT NULL,
            profile_pic TEXT
        )
    ''')
    db.execute('''
        CREATE TABLE IF NOT EXISTS senbatsu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    ''')
    db.execute('''
        CREATE TABLE IF NOT EXISTS member_senbatsu (
            member_id INTEGER,
            senbatsu_id INTEGER,
            FOREIGN KEY (member_id) REFERENCES member (id),
            FOREIGN KEY (senbatsu_id) REFERENCES senbatsu (id),
            PRIMARY KEY (member_id, senbatsu_id)
        )
    ''')
    db.commit()
    seed_db()

def seed_db():
    db = get_db()
    count = db.execute('SELECT COUNT(*) FROM member').fetchone()[0]
    if count == 0:
        # Strictly original 51 members from Generations 1, 2, and 3
        # Including Japanese names for that authentic feel
        members = [
            # Generation 1 & 1.5 (Team A)
            ("Tomomi Itano", "板野 友美", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/2/2a/AKB48_Itano_Tomomi_2011.jpg"),
            ("Yuki Usami", "宇佐美 友紀", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/e/e7/AKB48_Usami_Yuki_2006.jpg"),
            ("Kazumi Urano", "浦野 一美", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/6/6a/AKB48_Urano_Kazumi_2009.jpg"),
            ("Tomomi Oe", "大江 朝美", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/c/cc/AKB48_Ohe_Tomomi_2007.jpg"),
            ("Mai Oshima", "大島 麻衣", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/d/da/AKB48_Oshima_Mai_2009.jpg"),
            ("Ayumi Orii", "折井 あゆみ", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/1/1f/AKB48_Orii_Ayumi_2006.jpg"),
            ("Nozomi Kawasaki", "川崎 希", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/6/6f/AKB48_Kawasaki_Nozomi_2009.jpg"),
            ("Haruna Kojima", "小嶋 陽菜", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/7/7f/AKB48_Kojima_Haruna_2011.jpg"),
            ("Hitomi Komatani", "駒谷 仁美", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/0/01/AKB48_Komatani_Hitomi_2008.jpg"),
            ("Yukari Sato", "佐藤 由加理", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/0/02/AKB48_Sato_Yukari_2009.jpg"),
            ("Minami Takahashi", "高橋 みなみ", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/1/1b/AKB48_Takahashi_Minami_2011.jpg"),
            ("Hana Tojima", "戸島 花", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/d/d9/AKB48_Tojima_Hana_2008.jpg"),
            ("Rina Nakanishi", "中西 里菜", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/c/c5/AKB48_Nakanishi_Rina_2008.jpg"),
            ("Risa Narita", "成田 梨紗", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/d/d8/AKB48_Narita_Risa_2008.jpg"),
            ("Natsumi Hirajima", "平嶋 夏海", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/c/ce/AKB48_Hirajima_Natsumi_2011.jpg"),
            ("Michiru Hoshino", "星野 みちる", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/4/4e/AKB48_Hoshino_Michiru_2006.jpg"),
            ("Atsuko Maeda", "前田 敦子", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/f/f6/AKB48_Maeda_Atsuko_2011.jpg"),
            ("Kayano Masuyama", "増山 加弥乃", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/c/c9/AKB48_Masuyama_Kayano_2007.jpg"),
            ("Minami Minegishi", "峯岸 みなみ", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/4/42/AKB48_Minegishi_Minami_2011.jpg"),
            ("Shiho Watanabe", "渡辺 志穂", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/e/e4/AKB48_Watanabe_Shiho_2007.jpg"),
            ("Mariko Shinoda", "篠田 麻里子", "Team A", 1, "https://static.wikia.nocookie.net/akb48/images/4/45/AKB48_Shinoda_Mariko_2011.jpg"),
            
            # Generation 2 (Team K)
            ("Sayaka Akimoto", "秋元 才加", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/a/ab/AKB48_Akimoto_Sayaka_2011.jpg"),
            ("Yu Imai", "今井 優", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/5/5a/AKB48_Imai_Yu_2006.jpg"),
            ("Ayako Uemura", "上村 彩子", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/f/f3/AKB48_Uemura_Ayako_2006.jpg"),
            ("Ayaka Umeda", "梅田 彩佳", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/1/18/AKB48_Umeda_Ayaka_2011.jpg"),
            ("Yuko Oshima", "大島 優子", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/1/1f/AKB48_Oshima_Yuko_2011.jpg"),
            ("Megumi Ohori", "大堀 恵", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/0/09/AKB48_Ohori_Megumi_2009.jpg"),
            ("Manami Oku", "奥 真奈美", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/4/4c/AKB48_Oku_Manami_2011.jpg"),
            ("Erena Ono", "小野 恵令奈", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/3/33/AKB48_Ono_Erena_2010.jpg"),
            ("Tomomi Kasai", "河西 智美", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/9/91/AKB48_Kasai_Tomomi_2011.jpg"),
            ("Kana Kobayashi", "小林 香菜", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/2/25/AKB48_Kobayashi_Kana_2011.jpg"),
            ("Natsuki Sato", "佐藤 夏希", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/0/01/AKB48_Sato_Natsuki_2011.jpg"),
            ("Ayana Takada", "高田 彩奈", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/f/f1/AKB48_Takada_Ayana_2006.jpg"),
            ("Kayo Noro", "野呂 佳代", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/d/d0/AKB48_Noro_Kayo_2009.jpg"),
            ("Kaoru Hayano", "早野 薫", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/8/80/AKB48_Hayano_Kaoru_2009.jpg"),
            ("Yuka Masuda", "増田 有華", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/b/b7/AKB48_Masuda_Yuka_2011.jpg"),
            ("Natsumi Matsubara", "松原 夏海", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/2/2e/AKB48_Matsubara_Natsumi_2011.jpg"),
            ("Sae Miyazawa", "宮澤 佐江", "Team K", 2, "https://static.wikia.nocookie.net/akb48/images/b/b6/AKB48_Miyazawa_Sae_2011.jpg"),
            
            # Generation 3 (Team B)
            ("Naru Inoue", "井上 奈瑠", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/1/15/AKB48_Inoue_Naru_2008.jpg"),
            ("Aika Ota", "多田 愛佳", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/6/6c/AKB48_Ota_Aika_2011.jpg"),
            ("Yuki Kashiwagi", "柏木 由紀", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/2/2f/AKB48_Kashiwagi_Yuki_2011.jpg"),
            ("Haruka Katayama", "片山 陽加", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/4/4f/AKB48_Katayama_Haruka_2011.jpg"),
            ("Ayaka Kikuchi", "菊地 あやか", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/e/e6/AKB48_Kikuchi_Ayaka_2011.jpg"),
            ("Miki Saotome", "早乙女 美樹", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/5/58/AKB48_Saotome_Miki_2009.jpg"),
            ("Miku Tanabe", "田名部 生来", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/5/51/AKB48_Tanabe_Miku_2011.jpg"),
            ("Haruka Nakagawa", "仲川 遥香", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/e/e9/AKB48_Nakagawa_Haruka_2011.jpg"),
            ("Sayaka Nakaya", "仲谷 明香", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/5/54/AKB48_Nakaya_Sayaka_2011.jpg"),
            ("Reina Noguchi", "野口 玲菜", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/2/24/AKB48_Noguchi_Reina_2008.jpg"),
            ("Yuki Matsuoka", "松岡 由紀", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/1/16/AKB48_Matsuoka_Yuki_2009.jpg"),
            ("Rumi Yonezawa", "米沢 瑠美", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/b/b1/AKB48_Yonezawa_Rumi_2011.jpg"),
            ("Mayu Watanabe", "渡辺 麻友", "Team B", 3, "https://static.wikia.nocookie.net/akb48/images/5/5e/AKB48_Watanabe_Mayu_2011.jpg")
        ]
        db.executemany('INSERT INTO member (name, name_jp, team, generation, profile_pic) VALUES (?, ?, ?, ?, ?)', members)
        db.commit()

    # Seed Senbatsu
    senbatsu_list = [
        "Sakura no Hanabiratachi", "Skirt, Hirari", "Aitakatta", "Seifuku ga Jama wo Suru",
        "Keibetsu Shiteita Aijou", "BINGO!", "Boku no Taiyou", "Yuuhi wo Miteiru ka?",
        "Romance, Irane", "Sakura no Hanabiratachi 2008", "Baby! Baby! Baby!",
        "Oogoe Diamond", "10nen Zakura", "Namida Surprise!", "Iiwake Maybe",
        "RIVER", "Sakura no Shiori", "Ponytail to Shushu", "Heavy Rotation",
        "Beginner", "Chance no Junban", "Sakura no Ki ni Narou", "Everyday, Kachuusha",
        "Flying Get", "Kaze wa Fuiteiru", "Ue Kara Mariko", "GIVE ME FIVE!",
        "Manatsu no Sounds Good!", "Gingham Check", "UZA", "Eien Pressure",
        "So long!", "Sayonara Crawl", "Koi Suru Fortune Cookie"
    ]
    for s in senbatsu_list:
        db.execute('INSERT OR IGNORE INTO senbatsu (name) VALUES (?)', (s,))
    db.commit()
    
    # Accurate Senbatsu mapping for the 51 members (Filtered to only Gen 1-3)
    senbatsu_map = {
        "Sakura no Hanabiratachi": ["Tomomi Itano", "Yuki Usami", "Kazumi Urano", "Tomomi Oe", "Mai Oshima", "Ayumi Orii", "Nozomi Kawasaki", "Haruna Kojima", "Hitomi Komatani", "Yukari Sato", "Minami Takahashi", "Hana Tojima", "Rina Nakanishi", "Risa Narita", "Natsumi Hirajima", "Michiru Hoshino", "Atsuko Maeda", "Kayano Masuyama", "Minami Minegishi", "Shiho Watanabe"],
        "Skirt, Hirari": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Minami Takahashi", "Rina Nakanishi", "Risa Narita", "Atsuko Maeda"],
        "Aitakatta": ["Tomomi Itano", "Tomomi Oe", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Hana Tojima", "Rina Nakanishi", "Risa Narita", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Ayaka Umeda", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Kana Kobayashi", "Kayo Noro", "Natsumi Matsubara", "Sae Miyazawa"],
        "Seifuku ga Jama wo Suru": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Rina Nakanishi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Tomomi Kasai", "Yuko Oshima", "Erena Ono", "Yuka Masuda", "Sae Miyazawa"],
        "Keibetsu Shiteita Aijou": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Rina Nakanishi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Tomomi Kasai", "Yuko Oshima", "Kana Kobayashi", "Natsuki Sato", "Erena Ono", "Yuka Masuda", "Sae Miyazawa"],
        "BINGO!": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Rina Nakanishi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Manami Oku", "Erena Ono", "Tomomi Kasai", "Yuka Masuda", "Sae Miyazawa", "Yuki Kashiwagi", "Natsumi Hirajima", "Mayu Watanabe"],
        "Boku no Taiyou": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Rina Nakanishi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Mayu Watanabe"],
        "Yuuhi wo Miteiru ka?": ["Tomomi Itano", "Haruna Kojima", "Minami Takahashi", "Atsuko Maeda", "Minami Minegishi", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Mayu Watanabe"],
        "Romance, Irane": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Yukari Sato", "Mariko Shinoda", "Minami Takahashi", "Hana Tojima", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Ayaka Kikuchi", "Mayu Watanabe"],
        "Sakura no Hanabiratachi 2008": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Yukari Sato", "Mariko Shinoda", "Minami Takahashi", "Risa Narita", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Erena Ono", "Natsumi Matsubara", "Tomomi Kasai", "Sae Miyazawa", "Aika Ota", "Yuki Kashiwagi", "Ayaka Kikuchi", "Natsumi Hirajima", "Mayu Watanabe"],
        "Baby! Baby! Baby!": ["Tomomi Itano", "Mai Oshima", "Nozomi Kawasaki", "Haruna Kojima", "Yukari Sato", "Mariko Shinoda", "Minami Takahashi", "Rina Nakanishi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Ayaka Umeda", "Yuko Oshima", "Megumi Ohori", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Yuki Kashiwagi", "Ayaka Kikuchi", "Mayu Watanabe"],
        "Oogoe Diamond": ["Tomomi Itano", "Mai Oshima", "Nozomi Kawasaki", "Haruna Kojima", "Yukari Sato", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Yuki Kashiwagi", "Mayu Watanabe"],
        "10nen Zakura": ["Tomomi Itano", "Mai Oshima", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Minami Minegishi", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Namida Surprise!": ["Haruna Kojima", "Minami Minegishi", "Minami Takahashi", "Tomomi Itano", "Mariko Shinoda", "Atsuko Maeda", "Yuko Oshima", "Erena Ono", "Sae Miyazawa", "Tomomi Kasai", "Mayu Watanabe", "Yuki Kashiwagi"],
        "Iiwake Maybe": ["Mariko Shinoda", "Minami Takahashi", "Haruna Kojima", "Tomomi Itano", "Yukari Sato", "Minami Minegishi", "Atsuko Maeda", "Yuko Oshima", "Tomomi Kasai", "Erena Ono", "Sayaka Akimoto", "Sae Miyazawa", "Mayu Watanabe", "Yuki Kashiwagi", "Kazumi Urano", "Aika Ota"],
        "RIVER": ["Tomomi Itano", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Minami Minegishi", "Sayaka Akimoto", "Yuko Oshima", "Erena Ono", "Tomomi Kasai", "Sae Miyazawa", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Sakura no Shiori": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Sae Miyazawa", "Yuko Oshima", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Ponytail to Shushu": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Erena Ono", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Heavy Rotation": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Haruka Nakagawa", "Atsuko Maeda", "Sayaka Akimoto", "Tomomi Itano", "Yuko Oshima", "Erena Ono", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Beginner": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Chance no Junban": ["Haruna Kojima", "Haruka Nakagawa", "Atsuko Maeda", "Miku Tanabe", "Sakiko Matsui", "Tomomi Kasai", "Kana Kobayashi", "Natsuki Sato"],
        "Sakura no Ki ni Narou": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Everyday, Kachuusha": ["Aika Ota", "Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Ayaka Kikuchi", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Yuka Masuda", "Mayu Watanabe"],
        "Flying Get": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Sayaka Akimoto", "Tomomi Itano", "Yuko Oshima", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Yuka Masuda", "Mayu Watanabe"],
        "Kaze wa Fuiteiru": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Ue Kara Mariko": ["Haruna Kojima", "Mariko Shinoda", "Sayaka Akimoto", "Ayaka Umeda", "Minami Minegishi", "Tomomi Kasai"],
        "GIVE ME FIVE!": ["Haruna Kojima", "Mariko Shinoda", "Minami Takahashi", "Atsuko Maeda", "Tomomi Itano", "Yuko Oshima", "Minami Minegishi", "Sae Miyazawa", "Tomomi Kasai", "Yuki Kashiwagi", "Mayu Watanabe"],
        "Manatsu no Sounds Good!": ["Mariko Shinoda", "Minami Takahashi", "Haruna Kojima", "Atsuko Maeda", "Yuko Oshima", "Minami Minegishi", "Tomomi Itano", "Sae Miyazawa", "Yuki Kashiwagi", "Mayu Watanabe", "Tomomi Kasai"],
        "Gingham Check": ["Mariko Shinoda", "Minami Takahashi", "Haruna Kojima", "Yuko Oshima", "Minami Minegishi", "Tomomi Itano", "Sae Miyazawa", "Ayaka Umeda", "Yuki Kashiwagi", "Mayu Watanabe", "Tomomi Kasai"],
        "UZA": ["Mariko Shinoda", "Minami Takahashi", "Mayu Watanabe", "Yuko Oshima", "Tomomi Itano", "Haruna Kojima", "Yuki Kashiwagi", "Minami Minegishi"],
        "Eien Pressure": ["Mariko Shinoda", "Tomomi Itano", "Natsumi Matsubara", "Yuki Kashiwagi", "Ayaka Umeda"],
        "So long!": ["Mariko Shinoda", "Minami Takahashi", "Mayu Watanabe", "Tomomi Itano", "Yuko Oshima", "Yuki Kashiwagi", "Haruna Kojima", "Minami Minegishi"],
        "Sayonara Crawl": ["Ayaka Kikuchi", "Mariko Shinoda", "Minami Takahashi", "Mayu Watanabe", "Tomomi Itano", "Yuko Oshima", "Yuki Kashiwagi", "Haruna Kojima", "Sae Miyazawa"],
        "Koi Suru Fortune Cookie": ["Minami Takahashi", "Mariko Shinoda", "Mayu Watanabe", "Tomomi Itano", "Yuko Oshima", "Yuki Kashiwagi", "Haruna Kojima", "Sae Miyazawa"]
    }

    all_members_ids = {row['name']: row['id'] for row in db.execute('SELECT id, name FROM member').fetchall()}
    senbatsu_ids = {row['name']: row['id'] for row in db.execute('SELECT id, name FROM senbatsu').fetchall()}

    for s_name, m_names in senbatsu_map.items():
        s_id = senbatsu_ids[s_name]
        for m_name in m_names:
            if m_name in all_members_ids:
                m_id = all_members_ids[m_name]
                db.execute('INSERT OR IGNORE INTO member_senbatsu (member_id, senbatsu_id) VALUES (?, ?)', (m_id, s_id))
    db.commit()

def get_all_members(team=None):
    db = get_db()
    if team:
        members = db.execute('SELECT * FROM member WHERE team = ?', (team,)).fetchall()
    else:
        members = db.execute('SELECT * FROM member').fetchall()
    return [dict(ix) for ix in members]

def get_member_by_id(member_id):
    db = get_db()
    member = db.execute('SELECT * FROM member WHERE id = ?', (member_id,)).fetchone()
    if member:
        m_dict = dict(member)
        participations = db.execute('''
            SELECT s.name FROM senbatsu s
            JOIN member_senbatsu ms ON s.id = ms.senbatsu_id
            WHERE ms.member_id = ?
        ''', (member_id,)).fetchall()
        m_dict['senbatsu'] = [p['name'] for p in participations]
        return m_dict
    return None

def add_member(name, name_jp, team, generation):
    db = get_db()
    cursor = db.cursor()
    cursor.execute('INSERT INTO member (name, name_jp, team, generation) VALUES (?, ?, ?, ?)', (name, name_jp, team, generation))
    db.commit()
    return cursor.lastrowid

def get_all_senbatsu():
    db = get_db()
    senbatsu = db.execute('SELECT * FROM senbatsu').fetchall()
    return [dict(s) for s in senbatsu]

def get_members_by_senbatsu(senbatsu_id):
    db = get_db()
    members = db.execute('''
        SELECT m.* FROM member m
        JOIN member_senbatsu ms ON m.id = ms.member_id
        WHERE ms.senbatsu_id = ?
    ''', (senbatsu_id,)).fetchall()
    return [dict(m) for m in members]

def get_member_rankings():
    db = get_db()
    rankings = db.execute('''
        SELECT m.name, m.name_jp, m.team, COUNT(ms.senbatsu_id) as count
        FROM member m
        LEFT JOIN member_senbatsu ms ON m.id = ms.member_id
        GROUP BY m.id
        ORDER BY count DESC, m.name ASC
    ''').fetchall()
    return [dict(r) for r in rankings]
