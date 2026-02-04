import flet as ft
from datetime import datetime, timedelta, time


def parse_time(time_str):
    try:
        if ":" not in time_str:
            time_str += ":00"
        elif len(time_str.split(":")[1]) == 1:
            time_str += "0"
        return datetime.strptime(time_str, "%H:%M")
    except:
        return None


def berechne_pause(arbeitsdauer, unter_18):
    if unter_18:
        if arbeitsdauer <= timedelta(hours=6):
            return timedelta(minutes=30)
        elif arbeitsdauer <= timedelta(hours=8):
            return timedelta(minutes=60)
        else:
            return timedelta(minutes=60)
    else:
        if arbeitsdauer <= timedelta(hours=6):
            return timedelta()
        elif arbeitsdauer <= timedelta(hours=9):
            return timedelta(minutes=30)
        else:
            return timedelta(minutes=45)


def main(page: ft.Page):
    page.title = "Arbeitszeit-Rechner"
    page.theme_mode = "dark"
    page.window_maximized = True
    page.window_icon = "assets/icon.ico"
    

    page.fonts = {
        "Ndot": "fonts/NOTHING.ttf",
    }
    page.theme = ft.Theme()
    
    page.bgcolor = "#343434"

    
    page.window_resizable = True
    page.padding = 30
    page.scroll = "auto"

    def on_keyboard(e: ft.KeyboardEvent):
        if e.key == "Enter":
            berechne_click()

    page.on_keyboard_event = on_keyboard

    def time_to_string(t: time):
        return t.strftime("%H:%M")

    def handle_start_time_change(e):
        start_input.value = time_to_string(start_time_picker.value)
        page.update()

    def handle_end_time_change(e):
        end_input.value = time_to_string(end_time_picker.value)
        page.update()

   

    start_time_picker = ft.TimePicker(on_change=handle_start_time_change, confirm_text="Übernehmen")
    end_time_picker = ft.TimePicker(on_change=handle_end_time_change, confirm_text="Übernehmen")

    # Define controls without inline styles that need to be toggled
    title = ft.Text(" ⌚Arbeitszeit-Rechner", theme_style="headlineLarge", text_align="center")
    
    start_input = ft.TextField(
        label="🕓 Startzeit*",
        expand=True,
        suffix=ft.Container(
            content=ft.Text("🕒", size=25),
            on_click=lambda _: page.open(start_time_picker),
        ),
        border_color="#444444",
    )
    end_input = ft.TextField(
        label="🏁 Endzeit",
        expand=True,
        suffix=ft.Container(
            content=ft.Text("🕒", size=25),
            on_click=lambda _: page.open(end_time_picker),
        ),
        border_color="#444444",
    )
    pause_input = ft.TextField(
        label="⏸️ Pause", 
        expand=True,
        suffix=ft.Container(
            content=ft.Text("", size=25),
        ),
        border_color="#444444",
    )
    unter_18_checkbox = ft.Checkbox(label="🔞 Ich bin unter 18", value=False)
    berechnen_button = ft.ElevatedButton("✅ Berechnen")

    def on_toggle_font(e):
        set_font_style("Ndot" if e.control.value else None)

    font_toggle = ft.Checkbox(
        label="nothing?",
        value=False,
        on_change=on_toggle_font,
    )

    # Grids für die Kacheln
    results_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
        spacing=5,
        wrap=True,
        expand=True,
    )
    suggestions_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
        spacing=5,
        wrap=True,
        expand=True,
    )

    # Centralized style function
    def set_font_style(font_name=None):
        text_style = ft.TextStyle(size=22, font_family=font_name)
        label_style = ft.TextStyle(font_family=font_name)
        
        title.font_family = font_name
        
        start_input.text_style = text_style
        start_input.label_style = label_style
        
        end_input.text_style = text_style
        end_input.label_style = label_style
        
        pause_input.text_style = text_style
        pause_input.label_style = label_style
        
        unter_18_checkbox.label_style = label_style

        berechnen_button.style = ft.ButtonStyle(
            padding=20,
            text_style=text_style,
            bgcolor="#444444",
        )

        page.theme.font_family = font_name
        # Keep the toggle label in the custom font always
        font_toggle.label_style = ft.TextStyle(font_family="Ndot")
        
        page.update()

    def create_tile(icon: str, title: str, value: str, font_name: str):
        return ft.Container(
            width=180,
            height=150,
            content=ft.Column(
                [
                    ft.Text(title, size=16, weight=ft.FontWeight.BOLD, font_family=font_name),
                    ft.Text(icon, size=40),
                    ft.Text(value, size=16, weight=ft.FontWeight.W_500, font_family=font_name),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5,
            ),
            border=ft.border.all(2, "#767676"),
            border_radius=10,
            padding=10,
            
        )

    def berechne_click(e=None):
        start = parse_time(start_input.value.strip())
        ende_raw = end_input.value.strip()
        pause_raw = pause_input.value.strip()
        ist_unter_18 = unter_18_checkbox.value
        font_name = "Ndot" if font_toggle.value else None

        results_row.controls.clear()
        suggestions_row.controls.clear()

        if not start:
            tile = create_tile("❌", "Fehler", "Gültige Startzeit eingeben", font_name)
            results_row.controls.append(tile)
            page.update()
            return

        ende = None
        
        # Kachel für Startzeit immer anzeigen
        start_tile = create_tile("✅", "Start", start.strftime('%H:%M'), font_name)
        results_row.controls.append(start_tile)

        if ende_raw:
            ende = parse_time(ende_raw)
            if ende is None:
                tile = create_tile("❌", "Fehler", "Gültige Endzeit eingeben", font_name)
                results_row.controls.append(tile)
                page.update()
                return

            arbeitsdauer = ende - start
            
            if pause_raw:
                try:
                    pause_minuten = int(pause_raw)
                    pause = timedelta(minutes=pause_minuten)
                except ValueError:
                    tile = create_tile("❌", "Fehler", "Pause in Minuten prüfen", font_name)
                    results_row.controls.append(tile)
                    page.update()
                    return
            else:
                pause = berechne_pause(arbeitsdauer, ist_unter_18)
                
            netto = arbeitsdauer - pause
            soll = timedelta(hours=8)
            differenz = netto - soll
            vorzeichen = "+" if differenz.total_seconds() >= 0 else "-"
            stunden = abs(differenz.total_seconds()) / 3600

            results_row.controls.extend([
                create_tile("🏁", "Ende", ende.strftime('%H:%M'), font_name),
                create_tile("⏱️", "Brutto", str(arbeitsdauer), font_name),
                create_tile("☕", "Pause", str(pause), font_name),
                create_tile("💼", "Netto", str(netto), font_name),
                create_tile("📊", "Diff", f"{vorzeichen}{stunden:.2f} Std.", font_name),
            ])

        

        # Vorschläge
        varianten = [
            ("🔹 Unter 6h", timedelta(hours=6, minutes=0), berechne_pause(timedelta(hours=6, minutes=0), ist_unter_18)),
            ("🔹 Vertraglich (8h)", timedelta(hours=8), berechne_pause(timedelta(hours=8), ist_unter_18)),
            ("🔹 Unter 9h", timedelta(hours=9, minutes=0), berechne_pause(timedelta(hours=9, minutes=0), ist_unter_18)),
            ("🔹 Max 10h", timedelta(hours=10), berechne_pause(timedelta(hours=10), ist_unter_18)),
        ]

        for beschreibung, arbeitszeit, pause_v in varianten:
            endzeit = start + arbeitszeit + pause_v
            # auf nächste volle Minute runden
            endzeit += timedelta(seconds=30)
            endzeit = endzeit.replace(second=0, microsecond=0)
            netto = arbeitszeit
            differenz = netto - timedelta(hours=8)
            vorzeichen = "+" if differenz.total_seconds() >= 0 else "-"
            plusminus = f"{vorzeichen}{abs(differenz.total_seconds()) / 3600:.2f} std."
            
            tile = create_tile(
                beschreibung.split(" ")[0], 
                " ".join(beschreibung.split(" ")[1:]),
                f"{endzeit.strftime('%H:%M')} ({plusminus})",
                font_name
            )
            suggestions_row.controls.append(tile)

        page.update()

    unter_18_checkbox.on_change = berechne_click
    berechnen_button.on_click = berechne_click

    # Stilisiertes Container um Checkbox für Button-Look
    unter_18_styled = ft.Container(
        content=unter_18_checkbox,
        bgcolor="#444444",
        border_radius=50,
        padding=10,
        ink=True,
        on_hover=lambda e: setattr(e.control, "bgcolor", "#3a3a3a") if e.data == "true" else setattr(e.control, "bgcolor", "#2b2b2b"),
    )

    page.add(
        ft.Column(
            [
                ft.Stack(
                    [
                        ft.Row(
                            [title],
                            alignment=ft.MainAxisAlignment.CENTER
                        ),
                        ft.Row(
                            [font_toggle],
                            alignment=ft.MainAxisAlignment.END
                        )
                    ]
                ),
                ft.ResponsiveRow(
                    [
                        ft.Column([start_input], col={"sm": 12, "md": 4}),
                        ft.Column([end_input], col={"sm": 12, "md": 4}),
                        ft.Column([pause_input], col={"sm": 12, "md": 4}),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        berechnen_button,
                        unter_18_styled,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                ),
                ft.Divider(),
                results_row,
                ft.Divider(),
                ft.Row([suggestions_row], alignment=ft.MainAxisAlignment.CENTER),
            ],
            spacing=15,
            scroll=ft.ScrollMode.ADAPTIVE,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
    )

    # Set initial font style
    set_font_style(None)

ft.app(target=main, view=ft.FLET_APP, assets_dir="assets")
