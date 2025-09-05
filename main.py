import model
import mongo_client as db
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivy.uix.screenmanager import ScreenManager
from kivy.lang import Builder


class SignupScreen(MDScreen):
    pass

class LoginScreen(MDScreen):
    pass

class MainScreen(MDScreen):
    def do_predict(self):
        from kivymd.app import MDApp
        app = MDApp.get_running_app()
        ids = self.ids
        features = {
            'age': int(ids.age.text or 0),
            'sex': int(ids.sex.text or 0),
            'chest_pain': int(ids.chest_pain.text or 0),
            'resting_bp': int(ids.resting_bp.text or 0),
            'cholesterol': int(ids.cholesterol.text or 0),
            'fasting_blood_sugar': int(ids.fasting_blood_sugar.text or 0),
            'resting_ecg': int(ids.resting_ecg.text or 0),
            'max_heart_rate': int(ids.max_heart_rate.text or 0),
            'exercise_angina': int(ids.exercise_angina.text or 0),
            'oldpeak': float(ids.oldpeak.text or 0),
            'st_slope': int(ids.st_slope.text or 0)
        }

        # Use predict_risk directly from model.py
        result = model.predict_risk(features)

        # Save to history
        if app.username:
            import json
            db.save_history(app.username, json.dumps(features), json.dumps(result))

        app.result = result
        app.go_to_result()

    def do_logout(self):
        from kivymd.app import MDApp
        app = MDApp.get_running_app()
        app.logout()


class ResultScreen(MDScreen):
    def on_pre_enter(self):
        from kivymd.app import MDApp
        app = MDApp.get_running_app()
        label = self.ids.get('result_label')
        if label and app.result:
            label.text = f"Risk: {app.result['risk']}\nLevel: {app.result['label']}"


class HistoryScreen(MDScreen):
    def on_pre_enter(self):
        from kivymd.app import MDApp
        app = MDApp.get_running_app()
        grid = self.ids.get('history_grid')
        if grid:
            grid.clear_widgets()
            history = db.get_history(app.username)
            from kivy.uix.label import Label
            for item in history:
                txt = f"{item['created_at']}: {item['input']} => {item['result']}"
                grid.add_widget(Label(text=txt, size_hint_y=None, height=40))


class HeartApp(MDApp):
    def build(self):
        self.username = None
        self.result = None
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_hue = "A700"
        return Builder.load_file("kivy_app.kv")

    def signup(self, username, password):
        if db.create_user(username, password):
            self.go_to_login()
        else:
            # Show error (user exists)
            pass

    def login(self, username, password):
        if db.verify_user(username, password):
            self.username = username
            self.go_to_main()
        else:
            # Show error (invalid credentials)
            pass

    def go_to_signup(self):
        self.root.current = 'signup'

    def go_to_login(self):
        self.root.current = 'login'

    def go_to_main(self):
        self.root.current = 'main'

    def go_to_result(self):
        self.root.current = 'result'

    def go_to_history(self):
        self.root.current = 'history'

    def logout(self):
        self.username = None
        self.result = None
        self.go_to_login()


if __name__ == "__main__":
    HeartApp().run()
