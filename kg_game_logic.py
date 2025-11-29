class ReflexGameKG:
    def __init__(self):
        self.pontszam = 0
        self.aktualis_cel_index = None
        self.start_ido = None

    def uj_kor_KG(self, cel_index: int):
        self.aktualis_cel_index = cel_index
        self.start_ido = None

    def beallit_start_ido_KG(self, time_modul):
        self.start_ido = time_modul.time()

    def reakcioido_ms_KG(self, time_modul):
        stop = time_modul.time()
        return int((stop - self.start_ido) * 1000)


def szamolj_pontszam_KG(reakcio_ms: int) -> int:
    if reakcio_ms < 300:
        return 3
    elif reakcio_ms < 550:
        return 2
    else:
        return 1
