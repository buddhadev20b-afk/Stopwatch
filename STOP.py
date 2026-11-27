import time
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class StopwatchApp(App):

  def build(self):
    self.running = False
    self.start_time = 0
    self.elapsed_time = 0

    layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

    self.label = Label(text='00:00:00.00', font_size='48sp', bold=True)
    layout.add_widget(self.label)

    btn_layout = BoxLayout(spacing=15, size_hint=(1, 0.3))

    start_btn = Button(text='Start', font_size='20sp')
    start_btn.bind(on_press=self.start)

    stop_btn = Button(text='Stop', font_size='20sp')
    stop_btn.bind(on_press=self.stop)

    reset_btn = Button(text='Reset', font_size='20sp')
    reset_btn.bind(on_press=self.reset)

    btn_layout.add_widget(start_btn)
    btn_layout.add_widget(stop_btn)
    btn_layout.add_widget(reset_btn)

    layout.add_widget(btn_layout)
    return layout

  def update_clock(self, dt):
    if self.running:
      self.elapsed_time = time.time() - self.start_time
      hrs = int(self.elapsed_time // 3600)
      mins = int((self.elapsed_time % 3600) // 60)
      secs = int(self.elapsed_time % 60)
      centisecs = int((self.elapsed_time * 100) % 100)
      self.label.text = f'{hrs:02d}:{mins:02d}:{secs:02d}.{centisecs:02d}'

  def start(self, instance):
    if not self.running:
      self.start_time = time.time() - self.elapsed_time
      self.running = True
      Clock.schedule_interval(self.update_clock, 0.01)

  def stop(self, instance):
    if self.running:
      self.running = False
      Clock.unschedule(self.update_clock)

  def reset(self, instance):
    self.stop(instance)
    self.elapsed_time = 0
    self.label.text = '00:00:00.00'


if __name__ == '__main__':
  StopwatchApp().run()
  