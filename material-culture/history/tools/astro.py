"""Общие астрономические функции для eclipses.py и festivals.py (GauraLila, история).

Время: ephem принимает всемирное время (UT) и сам добавляет ΔT (для XV–XVI вв. ~150–250 с; NASA в каталоге даёт
близкие значения, разница — секунды). Календарь: до 15.10.1582 — юлианский; пролептический григорианский считаем
по юлианскому дню. Лунный месяц — аманта (от новолуния до новолуния), имя — по сидерическому знаку Солнца в момент
новолуния, с которого месяц начинается (Кумбха → пхалгуна, Мина → чайтра …); месяц без санкранти — адхика.
Сидерический зодиак — по аянамше Лахири (линейно, 50.29″/год); у бенгальских панджик эпохи (Сурья-сиддханта)
границы знаков могли отличаться на ~1–2 дня — у дат вблизи санкранти месяц помечается «на границе».
"""
import math

import ephem

PLACES = {
    'navadvipa': {'ru': 'Навадвипа', 'en': 'Navadvipa', 'lat': 23.40, 'lon': 88.37},
    'puri': {'ru': 'Пури', 'en': 'Puri', 'lat': 19.80, 'lon': 85.82},
}
EPH0 = 2415020.0  # юлианский день эпохи ephem (1899-12-31 12:00)
LUNAR_MONTHS = ['chaitra', 'vaishakha', 'jyeshtha', 'ashadha', 'shravana', 'bhadra', 'ashvina', 'kartika',
                'agrahayana', 'pausha', 'magha', 'phalguna']
LUNAR_RU = {'chaitra': 'чайтра', 'vaishakha': 'вайшакха', 'jyeshtha': 'джьештха', 'ashadha': 'ашадха',
            'shravana': 'шравана', 'bhadra': 'бхадра', 'ashvina': 'ашвина', 'kartika': 'картика',
            'agrahayana': 'аграхаяна', 'pausha': 'пауша', 'magha': 'магха', 'phalguna': 'пхалгуна'}
# солнечные (бенгальские) месяцы по знаку Солнца: Меша → байшакх … Мина → чойтро
SOLAR_RU = ['байшакх', 'джойштхо', 'ашарх', 'шрабон', 'бхадро', 'ашшин', 'картик', 'огрохаён', 'поуш', 'магх',
            'пхалгун', 'чойтро']
SOLAR_EN = ['Baishakh', 'Jyoishtho', 'Asharh', 'Shrabon', 'Bhadro', 'Ashshin', 'Kartik', 'Ogrohayon', 'Poush',
            'Magh', 'Phalgun', 'Choitro']
WEEKDAY_RU = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресенье']
WEEKDAY_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def jd_from_julian(y, m, d, h=0.0):
    """Юлианский день по дате юлианского календаря (h — часы UT)."""
    if m <= 2:
        y, m = y - 1, m + 12
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d - 1524.5 + h / 24.0


def ymd_from_jd(jd, gregorian):
    """(год, месяц, день, часы) по юлианскому дню; gregorian=True — пролептический григорианский."""
    z = math.floor(jd + 0.5)
    f = jd + 0.5 - z
    if gregorian:
        alpha = math.floor((z - 1867216.25) / 36524.25)
        a = z + 1 + alpha - math.floor(alpha / 4)
    else:
        a = z
    b = a + 1524
    c = math.floor((b - 122.1) / 365.25)
    d = math.floor(365.25 * c)
    e = math.floor((b - d) / 30.6001)
    day = b - d - math.floor(30.6001 * e)
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    return int(year), int(month), int(day), f * 24.0


def iso(jd, gregorian=False):
    y, m, d, _ = ymd_from_jd(jd, gregorian)
    return f'{y:04d}-{m:02d}-{d:02d}'


def hm(hours):
    hours %= 24.0
    h = int(hours)
    m = int(round((hours - h) * 60))
    if m == 60:
        h, m = (h + 1) % 24, 0
    return f'{h:02d}:{m:02d}'


def local_jd(jd_ut, place):
    """Юлианский день в местном среднем времени (LMT) места."""
    return jd_ut + PLACES[place]['lon'] / 360.0


def local_str(jd_ut, place):
    """'1486-02-18 22:42' — местное среднее время, юлианский календарь."""
    lj = round((local_jd(jd_ut, place) - 0.5) * 1440) / 1440 + 0.5  # округление до минуты (без «24:00»)
    y, m, d, h = ymd_from_jd(lj + 1e-7, False)
    return f'{y:04d}-{m:02d}-{d:02d} {hm(h)}'


def weekday(jd_local):
    """День недели гражданских суток (по местной полуночи)."""
    return int(math.floor(jd_local + 0.5)) % 7  # 0 = понедельник


def observer(place, jd_ut):
    o = ephem.Observer()
    o.lat, o.lon = str(PLACES[place]['lat']), str(PLACES[place]['lon'])
    o.elevation = 10
    o.pressure = 0  # без рефракции: порог видимости задаём сами
    o.date = jd_ut - EPH0
    return o


def alt_deg(body, place, jd_ut):
    o = observer(place, jd_ut)
    body.compute(o)
    return math.degrees(body.alt)


def ayanamsa(jd):
    """Аянамша Лахири (приближённо, линейно)."""
    return 23.853 + (jd - 2451545.0) / 365.25 * (50.29 / 3600.0)


def sun_moon_lon(jd_ut):
    d = jd_ut - EPH0
    s, m = ephem.Sun(d), ephem.Moon(d)
    ls = math.degrees(ephem.Ecliptic(s, epoch=d).lon)
    lm = math.degrees(ephem.Ecliptic(m, epoch=d).lon)
    return ls, lm


def elongation(jd_ut):
    ls, lm = sun_moon_lon(jd_ut)
    return (lm - ls) % 360.0


def tithi(jd_ut):
    """1–30: 1–15 шукла (15 — пурнима), 16–30 кришна (30 — амавасья)."""
    return int(elongation(jd_ut) // 12) + 1


def sid_sun(jd_ut):
    return (sun_moon_lon(jd_ut)[0] - ayanamsa(jd_ut)) % 360.0


def prev_new_moon(jd_ut):
    return float(ephem.previous_new_moon(jd_ut - EPH0)) + EPH0


def next_new_moon(jd_ut):
    return float(ephem.next_new_moon(jd_ut - EPH0)) + EPH0


def lunar_month(jd_ut):
    """Лунный месяц (аманта) момента: {'month', 'adhika', 'border', 'start', 'end', 'shaka'}."""
    nm0 = prev_new_moon(jd_ut)
    nm1 = next_new_moon(jd_ut)
    s0, s1 = sid_sun(nm0), sid_sun(nm1)
    sign0, sign1 = int(s0 // 30), int(s1 // 30)
    adhika = sign0 == sign1
    # имя: знак Солнца в начале месяца → месяц (Мина → чайтра; Меша → вайшакха …)
    name = LUNAR_MONTHS[(sign0 + 1) % 12]
    if adhika:
        name = LUNAR_MONTHS[(sign1 + 1) % 12]
    border = min(s0 % 30, 30 - s0 % 30) < 1.5 or min(s1 % 30, 30 - s1 % 30) < 1.5
    return {'month': name, 'adhika': adhika, 'border': border, 'start': nm0, 'end': nm1,
            'shaka': shaka_year(nm0, name)}


def shaka_year(nm_start, name):
    """Год Шака: начинается с месяца чайтра (аманта)."""
    y, m = ymd_from_jd(nm_start + 0.5, False)[:2]
    idx = LUNAR_MONTHS.index(name)
    # пауша/магха/пхалгуна, начавшиеся в январе–апреле, относятся к году Шака, начавшемуся прошлой весной
    if idx >= 9 and m <= 4:
        y -= 1
    return y - 78


def solar_month(jd_ut):
    """Бенгальский солнечный месяц (по знаку Солнца, Лахири) и приближённый день месяца."""
    s = sid_sun(jd_ut)
    sign = int(s // 30)
    day = int((s % 30) / 0.9856) + 1  # ≈ 1 градус в сутки
    return {'ru': SOLAR_RU[sign], 'en': SOLAR_EN[sign], 'day_approx': day}


def find_crossing(f, a, b, target, tol=1e-5):
    """Корень f(t)=target на [a,b] (f монотонна, учитываем переход 360→0 для элонгации)."""
    fa = (f(a) - target + 180) % 360 - 180
    for _ in range(60):
        m = (a + b) / 2
        fm = (f(m) - target + 180) % 360 - 180
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
        if b - a < tol:
            break
    return (a + b) / 2


def tithi_interval(nm_start, n):
    """Начало и конец титхи n (1–30) месяца, начавшегося новолунием nm_start (юлианские дни UT)."""
    def cross(k):  # момент, когда элонгация достигает 12·k градусов (≈ k суток после новолуния ± 1,5)
        return find_crossing(elongation, nm_start + k * 0.984 - 1.5, nm_start + k * 0.984 + 1.5, (12 * k) % 360)
    t0 = cross(n - 1) if n > 1 else nm_start
    return t0, cross(n)


def sunrise(place, jd_ut_noonish):
    """Восход Солнца (UT, юлианский день) в сутки около данного момента."""
    o = observer(place, jd_ut_noonish)
    o.pressure = 1010
    o.horizon = '-0:34'
    return float(o.previous_rising(ephem.Sun(), use_center=False)) + EPH0


def udaya_day(place, t0, t1):
    """Гражданский день (местная дата), на восходе которого стоит титхи [t0,t1).
    Если восходов в интервале нет (кшая-титхи) — день, в который титхи начинается; если два — первый."""
    lon = PLACES[place]['lon']
    # местная полночь дня начала титхи
    lj0 = t0 + lon / 360.0
    day0 = math.floor(lj0 + 0.5) - 0.5  # JD местной полуночи
    note = ''
    for k in range(0, 3):
        mid = day0 + k - lon / 360.0  # местная полночь в UT
        sr = sunrise(place, mid + 0.75)
        if t0 <= sr < t1:
            return mid + lon / 360.0 + 0.5, note
    return day0 + 0.5, 'кшая'
