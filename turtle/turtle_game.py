from dataclasses import dataclass
import random
import turtle


@dataclass(frozen=True)
class GameConfig:
    width: int = 500
    height: int = 500
    step: int = 20
    boundary: int = 220
    spawn_range: int = 200
    collect_distance: float = 25.0
    frame_delay_ms: int = 16


class TargetGame:
    def __init__(self, config: GameConfig | None = None) -> None:
        self.config = config if config is not None else GameConfig()
        self.score: int = 0
        self.running: bool = True

        self.screen = turtle.Screen()
        self.screen.title("target")
        self.screen.bgcolor("navy")
        self.screen.setup(width=self.config.width, height=self.config.height)
        self.screen.tracer(0)

        self.player = turtle.Turtle()
        self.player.shape("turtle")
        self.player.color("lightgreen")
        self.player.penup()
        self.player.speed(0)

        self.target = turtle.Turtle()
        self.target.shape("circle")
        self.target.color("gold")
        self.target.penup()
        self.target.speed(0)
        self.target.goto(100, 100)

        self.hud = turtle.Turtle()
        self.hud.color("white")
        self.hud.penup()
        self.hud.hideturtle()
        self.hud.goto(0, 210)

        self._bind_events()
        self._render_score()

    def _bind_events(self) -> None:

        canvas = self.screen.getcanvas()
        canvas.winfo_toplevel().protocol("WM_DELETE_WINDOW", self.stop)

        self.screen.listen()
        self.screen.onkey(self.move_up, "Up")
        self.screen.onkey(self.move_down, "Down")
        self.screen.onkey(self.move_left, "Left")
        self.screen.onkey(self.move_right, "Right")

    def move_up(self) -> None:

        if not self.running:
            return
        next_y = self.player.ycor() + self.config.step
        self.player.sety(min(next_y, self.config.boundary))

    def move_down(self) -> None:

        if not self.running:
            return
        next_y = self.player.ycor() - self.config.step
        self.player.sety(max(next_y, -self.config.boundary))

    def move_left(self) -> None:

        if not self.running:
            return
        next_x = self.player.xcor() - self.config.step
        self.player.setx(max(next_x, -self.config.boundary))

    def move_right(self) -> None:

        if not self.running:
            return
        next_x = self.player.xcor() + self.config.step
        self.player.setx(min(next_x, self.config.boundary))

    def _respawn_target(self) -> None:

        span = self.config.spawn_range
        x = random.randint(-span, span)
        y = random.randint(-span, span)
        self.target.goto(x, y)

    def _render_score(self) -> None:

        self.hud.clear()
        self.hud.write(
            f"score: {self.score}",
            align="center",
            font=("Arial", 16, "bold"),
        )

    def _tick(self) -> None:

        if not self.running:
            return

        try:
            if self.player.distance(self.target) < self.config.collect_distance:
                self._respawn_target()
                self.score += 1
                self._render_score()

            self.screen.update()
            self.screen.ontimer(self._tick, self.config.frame_delay_ms)
        except turtle.Terminator:
            self.running = False

    def run(self) -> None:

        self._tick()
        try:
            self.screen.mainloop()
        except turtle.Terminator:
            self.running = False

    def stop(self) -> None:

        self.running = False
        try:
            self.screen.bye()
        except turtle.Terminator:
            pass


def main() -> None:

    game = TargetGame()
    game.run()


if __name__ == "__main__":
    main()
