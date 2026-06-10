# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Bình thường
    ("ShowMaker", "15", "0", "10"), # Deaths = 0
    ("Chovy", "12", "ba", "5")      # Lỗi API
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for record in player_stats:
        name, kills, death, assists = record
        try:
            kills = int(kills)
            deaths = int(death)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
process_stats(data)
