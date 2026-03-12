import reflex as rx

class State(rx.State):
    count: int = 0

    @rx.event
    def increment(self):
        self.count += 1

    @rx.event
    def decrement(self):
        self.count -= 1

def index():
    return rx.hstack(
        rx.button(
            "➖",
            color_scheme="red",
            on_click=State.decrement,
        ),
        rx.heading(State.count, font_size="2rem"),
        rx.button(
            "➕",
            color_scheme="green",
            on_click=State.increment,
        ),
        spacing="4",
    )

app = rx.App()
app.add_page(index)