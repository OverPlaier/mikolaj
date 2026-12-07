import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Generator Świętego Mikołaja", layout="centered")
st.title("🎅 Interaktywny Generator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego!")

# Panel boczny - Kontrolery kolorów
st.sidebar.header("Ustawienia Wyglądu")
kolor_ubrania = st.sidebar.color_picker("Kolor płaszcza i czapki", "#B91C1C")
kolor_skory = st.sidebar.color_picker("Kolor skóry", "#FDBA74")
grubosc_brody = st.sidebar.slider("Gęstość / Długość brody", 0.4, 0.8, 0.65, 0.05)

# Renderowanie rysunku
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')

# Tło - Zimowa, ciemnogranatowa noc
ax.set_facecolor('#0F172A')
fig.patch.set_facecolor('#0F172A')

# 1. Tułów / Płaszcz (Dostosowywany kolor)
ramiona = patches.Ellipse((0, -0.9), 1.5, 0.9, color=kolor_ubrania, zorder=1)
ax.add_patch(ramiona)

# Białe puszyste obszycie na środku płaszcza
plisa = patches.Rectangle((-0.08, -1.25), 0.16, 0.6, color='#F8FAFC', zorder=2)
ax.add_patch(plisa)

# Eleganckie złote guziki
guzik1 = patches.Circle((0, -0.75), 0.03, color='#F59E0B', zorder=3)
guzik2 = patches.Circle((0, -0.95), 0.03, color='#F59E0B', zorder=3)
ax.add_patch(guzik1)
ax.add_patch(guzik2)

# 2. WŁOSY (Dodane puszyste boki głowy i za uszami)
wlosy_l = patches.Circle((-0.35, 0.25), 0.12, color='#E2E8F0', zorder=3)
wlosy_p = patches.Circle((0.35, 0.25), 0.12, color='#E2E8F0', zorder=3)
wlosy_baza_l = patches.Circle((-0.33, 0.25), 0.11, color='#FFFFFF', zorder=4)
wlosy_baza_p = patches.Circle((0.33, 0.25), 0.11, color='#FFFFFF', zorder=4)
ax.add_patch(wlosy_l)
ax.add_patch(wlosy_p)
ax.add_patch(wlosy_baza_l)
ax.add_patch(wlosy_baza_p)

# 3. SZEROKA, WIELOWARSTWOWA BRODA (Ulepszona)
broda_warstwa1 = patches.Wedge((0, -0.1), grubosc_brody, 180, 360, color='#E2E8F0', zorder=2)
broda_warstwa2 = patches.Wedge((0, -0.15), grubosc_brody - 0.08, 190, 350, color='#F1F5F9', zorder=3)
broda_warstwa3 = patches.Wedge((0, -0.2), grubosc_brody - 0.15, 195, 345, color='#FFFFFF', zorder=3)
ax.add_patch(broda_warstwa1)
ax.add_patch(broda_warstwa2)
ax.add_patch(broda_warstwa3)

# 4. Twarz (Dostosowywany kolor)
twarz = patches.Circle((0, 0.2), 0.4, color=kolor_skory, zorder=4)
ax.add_patch(twarz)

# Różowe policzki
policzek_l = patches.Circle((-0.22, 0.15), 0.08, color='#FCA5A5', alpha=0.5, zorder=5)
policzek_p = patches.Circle((0.22, 0.15), 0.08, color='#FCA5A5', alpha=0.5, zorder=5)
ax.add_patch(policzek_l)
ax.add_patch(policzek_p)

# 5. Przyjazne oczy z refleksami świetlnymi
oko_l = patches.Circle((-0.15, 0.25), 0.03, color='#1E293B', zorder=5)
oko_p = patches.Circle((0.15, 0.25), 0.03, color='#1E293B', zorder=5)
ax.add_patch(oko_l)
ax.add_patch(oko_p)

blask_l = patches.Circle((-0.14, 0.26), 0.01, color='white', zorder=6)
blask_p = patches.Circle((0.16, 0.26), 0.01, color='white', zorder=6)
ax.add_patch(blask_l)
ax.add_patch(blask_p)

# Puszyste białe brwi
brw_l = patches.FancyBboxPatch((-0.22, 0.31), 0.14, 0.04, color='#FFFFFF', boxstyle="round,pad=0.01", zorder=5)
brw_p = patches.FancyBboxPatch((0.08, 0.31), 0.14, 0.04, color='#FFFFFF', boxstyle="round,pad=0.01", zorder=5)
ax.add_patch(brw_l)
ax.add_patch(brw_p)

# 6. Zakręcone wąsy
was_l = patches.Wedge((-0.1, 0.1), 0.22, 30, 210, color='#FFFFFF', zorder=6)
was_p = patches.Wedge((0.1, 0.1), 0.22, 330, 150, color='#FFFFFF', zorder=6)
ax.add_patch(was_l)
ax.add_patch(was_p)

# Okrągły czerwony nosek
nosek = patches.Circle((0, 0.13), 0.07, color='#EF4444', zorder=7)
ax.add_patch(nosek)

# 7. Czapka mikołajowa (Dostosowywany kolor)
czapka_dol = patches.Polygon([[-0.38, 0.42], [0.38, 0.42], [0.35, 0.45], [-0.35, 0.45]], color=kolor_ubrania, zorder=5)
czapka_gora = patches.Polygon([[-0.36, 0.44], [0.2, 0.85], [0.35, 0.82], [0.36, 0.44]], color=kolor_ubrania, zorder=5)
ax.add_patch(czapka_dol)
ax.add_patch(czapka_gora)

# Puszyste, białe futerko (mankiet czapki)
futerko_czapki = patches.FancyBboxPatch((-0.38, 0.38), 0.76, 0.1, color='#F8FAFC', boxstyle="round,pad=0.03", zorder=6)
ax.add_patch(futerko_czapki)

# Pompon
pompon = patches.Circle((0.32, 0.85), 0.08, color='#F8FAFC', zorder=6)
ax.add_patch(pompon)

# 8. Magiczne gwiazdy w tle
gwiazdy = [(-1.1, 1.1), (1.1, 1.0), (-1.0, -0.4), (1.0, -0.5), (-1.2, 0.3), (1.2, 0.2), (-0.4, 1.2), (0.4, 1.2)]
for x, y in gwiazdy:
    ax.plot(x, y, marker='*', markersize=10, color='#FEF08A', markeredgecolor='#EAB308', zorder=0)

# Limity i estetyka wykresu
plt.xlim(-1.4, 1.4)
plt.ylim(-1.2, 1.4)
plt.axis('off')

# Wyświetlenie wykresu w Streamlit
st.pyplot(fig)
