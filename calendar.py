
import calendar

def display_calendar_with_festivals(year):
    festivals = {
        1: [(1, "New Year's Day"), (6, "Guru Gobind Singh Jayanti"), (12, "Swami Vivekananda Jayanti"), 
            (13, "Hazarat Ali's Birthday"), (13, "Lohri"), (14, "Makar Sankranti"), (14, "Pongal"), 
            (26, "Republic Day")],
        2: [(2, "Vasant Panchami"), (26, "Maha Shivaratri")],
        3: [(1, "Ramkrishna Jayanti"), (14, "Holi"), (17, "Chhatrapati Shivaji Maharaj Jayanti")],
        4: [(14, "Birthday of Dr. B. R. Ambedkar"), (18, "Good Friday"), (21, "Easter Monday")],
        5: [(12, "Buddha Purnima")],
        6: [(7, "Id-ul-Zuha (Bakrid)"), (9, "Whit Monday"), (27, "Rath Yatra")],
        7: [(6, "Muharram")],
        8: [(15, "Independence Day"), (16, "Janmashtami")],
        9: [(5, "Id-e-Milad")],
        10: [(2, "Mahatma Gandhi's Birthday"), (20, "Diwali")],
        11: [],
        12: [(25, "Christmas")]
    }

    for month in range(1, 13):
        print(calendar.month(year, month))
        print("Festivals in this month:")
        if month in festivals:
            for day, festival in festivals[month]:
                print(f"  {day}: {festival}")
        else:
            print("  None")
        print("\n" + "="*20 + "\n")

if __name__ == "__main__":
    display_calendar_with_festivals(2025)
