{\rtf1\ansi\ansicpg1252\cocoartf2761
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 from kivy.app import App\
from kivy.uix.screenmanager import ScreenManager, Screen\
from kivy.uix.floatlayout import FloatLayout\
from kivy.uix.label import Label\
from kivy.uix.button import Button\
from kivy.clock import Clock\
from kivy.core.window import Window\
\
from datetime import datetime\
import time\
import psutil\
import random\
\
\
class ClockScreen(Screen):\
    pass\
\
\
class RideScreen(Screen):\
    pass\
\
\
class SummaryScreen(Screen):\
    pass\
\
\
class BikeApp(App):\
\
    ride_active = False\
    speed = 0.0\
    distance = 0.0\
    samples = []\
    start_time = 0\
\
    def build(self):\
\
        self.sm = ScreenManager()\
\
        # CLOCK SCREEN\
        clock = ClockScreen(name="clock")\
        cl = FloatLayout()\
\
        clock.battery = Label(\
            text="Battery 100%",\
            pos_hint=\{"top": 1\}\
        )\
\
        clock.clock = Label(\
            text="00:00",\
            font_size=80,\
            center=(Window.width / 2, Window.height / 2)\
        )\
\
        cl.add_widget(clock.battery)\
        cl.add_widget(clock.clock)\
\
        clock.add_widget(cl)\
\
        # RIDE SCREEN\
        ride = RideScreen(name="ride")\
        rl = FloatLayout()\
\
        ride.battery = Label(\
            text="Battery 100%",\
            pos_hint=\{"top": 1\}\
        )\
\
        ride.speed = Label(\
            text="0.0 MPH",\
            font_size=70,\
            center=(Window.width / 2, Window.height / 2 + 50)\
        )\
\
        ride.button = Button(\
            text="START",\
            size_hint=(0.5, 0.15),\
            pos_hint=\{"center_x": 0.5, "y": 0.05\}\
        )\
\
        ride.button.bind(on_release=self.toggle_ride)\
\
        rl.add_widget(ride.battery)\
        rl.add_widget(ride.speed)\
        rl.add_widget(ride.button)\
\
        ride.add_widget(rl)\
\
        # SUMMARY SCREEN\
        summary = SummaryScreen(name="summary")\
        sl = FloatLayout()\
\
        summary.battery = Label(\
            text="Battery 100%",\
            pos_hint=\{"top": 1\}\
        )\
\
        summary.title = Label(\
            text="Ride Finished",\
            font_size=40,\
            center=(Window.width / 2, Window.height / 2 + 120)\
        )\
\
        summary.time = Label(\
            text="Time: 00:00",\
            center=(Window.width / 2, Window.height / 2 + 40)\
        )\
\
        summary.avg = Label(\
            text="Avg MPH: 0.0",\
            center=(Window.width / 2, Window.height / 2)\
        )\
\
        summary.distance = Label(\
            text="Distance: 0.0 mi",\
            center=(Window.width / 2, Window.height / 2 - 40)\
        )\
\
        sl.add_widget(summary.battery)\
        sl.add_widget(summary.title)\
        sl.add_widget(summary.time)\
        sl.add_widget(summary.avg)\
        sl.add_widget(summary.distance)\
\
        summary.add_widget(sl)\
\
        self.sm.add_widget(clock)\
        self.sm.add_widget(ride)\
        self.sm.add_widget(summary)\
\
        Clock.schedule_interval(self.update_clock, 1)\
        Clock.schedule_interval(self.update_battery, 5)\
        Clock.schedule_interval(self.update_speed, 1)\
\
        Window.bind(on_touch_move=self.swipe)\
\
        return self.sm\
\
    def update_clock(self, dt):\
        self.sm.get_screen("clock").clock.text = datetime.now().strftime("%H:%M")\
\
    def update_battery(self, dt):\
\
        try:\
            battery = psutil.sensors_battery().percent\
        except:\
            battery = 100\
\
        for screen in ["clock", "ride", "summary"]:\
            self.sm.get_screen(screen).battery.text = f"Battery \{battery\}%"\
\
    def update_speed(self, dt):\
\
        if self.ride_active:\
\
            self.speed = round(random.uniform(6, 18), 1)\
\
            self.samples.append(self.speed)\
\
            self.distance += self.speed / 3600\
\
        else:\
            self.speed = 0.0\
\
        self.sm.get_screen("ride").speed.text = f"\{self.speed\} MPH"\
\
    def toggle_ride(self, instance):\
\
        ride = self.sm.get_screen("ride")\
\
        if not self.ride_active:\
\
            self.ride_active = True\
            self.samples = []\
            self.distance = 0\
            self.start_time = time.time()\
\
            ride.button.text = "STOP"\
\
        else:\
\
            self.ride_active = False\
            ride.button.text = "START"\
\
            self.show_summary()\
\
    def show_summary(self):\
\
        summary = self.sm.get_screen("summary")\
\
        duration = int(time.time() - self.start_time)\
\
        mins = duration // 60\
        secs = duration % 60\
\
        avg = 0\
\
        if self.samples:\
            avg = round(sum(self.samples) / len(self.samples), 1)\
\
        summary.time.text = f"Time: \{mins:02\}:\{secs:02\}"\
        summary.avg.text = f"Avg MPH: \{avg\}"\
        summary.distance.text = f"Distance: \{round(self.distance,1)\} mi"\
\
        self.sm.current = "summary"\
\
    def swipe(self, window, touch):\
\
        if self.sm.current == "summary":\
            return False\
\
        if touch.dx < -50:\
            if self.sm.current == "clock":\
                self.sm.current = "ride"\
\
        if touch.dx > 50:\
            if self.sm.current == "ride":\
                self.sm.current = "clock"\
\
        return False\
\
\
BikeApp().run()}