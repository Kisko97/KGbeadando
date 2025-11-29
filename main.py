import tkinter
import random
import time
from kg_game_logic import ReflexGameKG, szamolj_pontszam_KG


class ReflexJatek:

    def __init__(self, root):
        self.root = root
        self.root.title("Reflex játék KG")
        self.root.geometry("450x480")
        self.root.resizable(False, False)

        self.jatek = ReflexGameKG()

        self.jatek_aktiv = False
        self.kor_szamlalo = 0
        self.reakcio_idok = []

        self.pont_label = tkinter.Label(root, text="Pontszám: 0", font=("Arial", 16))
        self.pont_label.pack(pady=10)

        self.start_btn = tkinter.Button(root, text="START", font=("Arial", 14), width=12, command=self.start_jatek_KG)
        self.start_btn.pack(pady=10)

        self.gombok = []
        frame = tkinter.Frame(root)
        frame.pack()

        index = 0
        for r in range(2):
            for c in range(2):
                canvas = tkinter.Canvas(
                    frame,
                    width=120,
                    height=120,
                    bg="white",
                    highlightthickness=0
                )

                canvas.grid(row=r, column=c, padx=15, pady=15)

                if index == 0:
                    canvas.create_oval(
                        20, 20, 100, 100,
                        fill="lightgray",
                        outline="black",
                        width=2
                    )

                elif index == 1:
                    canvas.create_rectangle(
                        20, 20, 100, 100,
                        fill="lightgray",
                        outline="black",
                        width=2
                    )

                elif index == 2:
                    canvas.create_polygon(
                        60, 20, 100, 100, 20, 100,
                        fill="lightgray",
                        outline="black",
                        width=2
                    )

                elif index == 3:
                    canvas.create_polygon(
                        60, 20, 100, 60, 60, 100, 20, 60,
                        fill="lightgray",
                        outline="black",
                        width=2
                    )

                canvas.bind("<Button-1>", lambda e, idx=index: self.gomb_kattintas_KG(idx))

                self.gombok.append(canvas)
                index += 1

    def start_jatek_KG(self):
        self.jatek_aktiv = True
        self.kor_szamlalo = 0
        self.jatek.pontszam = 0
        self.reakcio_idok.clear()

        self.pont_label.config(text="Pontszám: 0")
        self.start_btn.config(state="disabled")

        self.uj_kor_KG()

    def uj_kor_KG(self):
        if self.kor_szamlalo >= 10:
            self.jatek_vege_KG()
            return

        for b in self.gombok:
            b.config(bg="white")

        indexek = list(range(len(self.gombok)))
        random.shuffle(indexek)
        cel_index = random.choice(indexek)

        self.jatek.uj_kor_KG(cel_index)

        keses = random.randint(1000, 2000)
        self.root.after(keses, self.zold_jeloles_KG)

    def zold_jeloles_KG(self):
        cel = self.jatek.aktualis_cel_index
        self.gombok[cel].config(bg="lightgreen")
        self.jatek.beallit_start_ido_KG(time)

    def gomb_kattintas_KG(self, idx):
        if not self.jatek_aktiv:
            return

        if self.jatek.start_ido is None:
            return

        cel = self.jatek.aktualis_cel_index

        if idx == cel:
            reakcio_ms = self.jatek.reakcioido_ms_KG(time)
            self.reakcio_idok.append(reakcio_ms)

            pont = szamolj_pontszam_KG(reakcio_ms)
            self.jatek.pontszam += pont

            self.pont_label.config(
                text=f"Pontszám: {self.jatek.pontszam}  "
                     f"(Reakcióidő: {reakcio_ms} ms, +{pont})"
            )
        else:
            self.pont_label.config(
                text=f"Pontszám: {self.jatek.pontszam}  (Rossz gomb, 0 pont)"
            )

        self.kor_szamlalo += 1
        self.uj_kor_KG()


    def jatek_vege_KG(self):
        for b in self.gombok:
            b.config(bg="white")

        self.jatek_aktiv = False

        if self.reakcio_idok:
            atlag = int(sum(self.reakcio_idok) / len(self.reakcio_idok))
        else:
            atlag = 0

        self.pont_label.config(
            text=f"VÉGE!\nPontszám: {self.jatek.pontszam}\n"
                 f"Átlagos reakcióidő: {atlag} ms"
        )

        self.start_btn.config(state="normal")


if __name__ == "__main__":
    root = tkinter.Tk()
    app = ReflexJatek(root)
    root.mainloop()
