
import arcade
arcade.open_window(400, 400, "Arcade Example")
arcade.start_render()
arcade.draw_circle_filled(200, 200, 50, arcade.color.BLUE)
arcade.finish_render()
arcade.run()