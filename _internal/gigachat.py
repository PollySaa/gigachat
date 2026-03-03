import customtkinter as ctk
import requests
import json
from auth import getToken


class GigaChatApp:
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("GigaChat")
        self.window.geometry("800x600")
        self.token = None
        self.headers = None
        self.init_token()
        self.setup_ui()

    def init_token(self):
        self.token = getToken()
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }

    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self.window)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="GigaChat Assistant",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=10)
        self.chat_frame = ctk.CTkFrame(self.main_frame)
        self.chat_frame.pack(fill="both", expand=True, padx=10, pady=10)
        self.chat_history = ctk.CTkTextbox(
            self.chat_frame,
            wrap="word",
            font=ctk.CTkFont(size=14)
        )
        self.chat_history.pack(fill="both", expand=True, padx=5, pady=5)
        self.chat_history.configure(state="disabled")
        self.input_frame = ctk.CTkFrame(self.main_frame)
        self.input_frame.pack(fill="x", padx=10, pady=10)
        self.question_entry = ctk.CTkEntry(
            self.input_frame,
            placeholder_text="",
            height=40,
            font=ctk.CTkFont(size=12)
        )
        self.question_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.question_entry.bind("<Return>", self.send_question_event)
        self.send_button = ctk.CTkButton(
            self.input_frame,
            text="Отправить",
            command=self.send_question,
            height=40,
            width=100
        )
        self.send_button.pack(side="right", padx=(0, 5))
        self.clean_chat = ctk.CTkButton(
            self.input_frame,
            text="Очистить",
            command=self.clear_chat,
            height=40,
            width=100
        )
        self.clean_chat.pack(side="right")

    def send_question_event(self, event):
        self.send_question()

    def clear_chat(self):
        self.chat_history.configure(state="normal")
        self.chat_history.insert(0.0, 'Поле очищено.\n')
        self.chat_history.configure(state="disabled", exportselection=True)

    def send_question(self):
        question = self.question_entry.get().strip()
        if not question:
            return

        self.question_entry.delete(0, "end")
        self.addToChat("Вы", question)
        self.send_button.configure(state="disabled")
        self.clean_chat.configure(state="disabled")
        self.window.update()
        self.process_question(question)

    def process_question(self, question):
        try:
            if not self.headers:
                self.init_token()

            response = self.request(question)

            try:
                response_json = json.loads(response)
                if 'choices' in response_json and len(response_json['choices']) > 0:
                    answer = response_json['choices'][0]['message']['content']
                else:
                    answer = "Не удалось получить ответ от GigaChat"
            except:
                answer = response

            self.addToChat("GigaChat", answer)

        except Exception as e:
            self.showError(f"Ошибка: {str(e)}")

        finally:
            self.finish_processing()

    def request(self, question):
        data = {
            "model": "GigaChat",
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ],
            "stream": False,
            "repetition_penalty": 1,
        }
        url = 'https://gigachat.devices.sberbank.ru/api/v1/chat/completions'

        response = requests.post(url, headers=self.headers, json=data, verify=False)
        return response.text

    def addToChat(self, sender, message):
        self.chat_history.configure(state="normal")
        self.chat_history.insert("end", f"{sender}: {message}\n\n")
        self.chat_history.see("end")
        self.chat_history.configure(state="disabled")

    def finish_processing(self):
        self.progressbar.stop()
        self.progressbar.set(0)
        self.send_button.configure(state="normal")
        self.clean_chat.configure(state="normal")
        self.question_entry.focus()

    def showError(self, error_message):
        self.addToChat("Ошибка", f"{error_message}")
        self.finish_processing()

    def run(self):
        self.window.mainloop()