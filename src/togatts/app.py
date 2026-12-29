import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from mylocale.TR import TR
import locale
from gtts import gTTS

platform = toga.platform.current_platform

if platform != "android" and platform != "ios":
    import playsound
    from pathlib import Path
else:
    from android.media import MediaPlayer
    from os.path import dirname, join


class TogaTTS(toga.App):
    def startup(self):
        if platform == "android":
            languages = ["de", "en", "eo"]
        else:
            languages = ["de", "en", "eo"]
        if platform == "android":
            self.lang = str(
                self._impl.native.getResources().getConfiguration().getLocales().get(0)
            ).split("_")[0]
            # self.formal_name = (
            #    tr.tr( target_key="FORMALNAME", langcode=self.lang),
            # )

        else:
            self.lang = locale.getlocale()[0].split("_")[0]
        self.file = f"{self.paths.app.absolute()}/resources/localisation.csv"
        main_box = toga.Box()
        tr = TR(csv_file=self.file, langcode=self.lang)
        self.text = toga.MultilineTextInput(
            placeholder=tr.tr(target_key="TEXTPLACEHOLDER", langcode=self.lang),
            style=Pack(margin=10, flex=1),
        )
        self.select_lang = toga.Selection(
            items=languages, style=Pack(margin=10, flex=1)
        )
        speak_button = toga.Button(
            text=tr.tr(target_key="SPEAKBUTTON", langcode=self.lang),
            style=Pack(margin=10, flex=1),
            on_press=lambda _: self.speak(text=self.text.value),
        )
        save_button = toga.Button(
            text=tr.tr(target_key="SAVEBUTTON", langcode=self.lang),
            style=Pack(margin=10, flex=1),
            on_press=lambda _: self.save(text=self.text.value),
        )
        main_box.add(self.text)
        main_box.add(self.select_lang)
        main_box.add(speak_button)
        main_box.add(save_button)
        main_box.style.direction = "column"
        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()

    def speak(self, text):
        path = f"{self.paths.app.absolute()}/resources/tmp.mp3"
        tts = gTTS(text=text, lang=self.select_lang.value)
        tts.save(path)
        if platform != "android" and platform != "ios":
            sound = path
            playsound.playsound(sound=sound)
        else:
            player = MediaPlayer()
            sound = path  # "resources/happy-birthday-whistled.wav"
            player.setDataSource(sound)
            player.prepare()
            player.start()

    def save(self, text):
        path = f"{self.paths.app.absolute()}/resources/tmp.mp3"
        tts = gTTS(text=text, lang=self.select_lang.value)
        tts.save(path)


def main():
    return TogaTTS()
