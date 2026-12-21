
import customtkinter as ctk
from tkinter import messagebox
from threading import Thread
from automation.browser import open_eniac

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class LoginApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Academic Flow")
        self.geometry("520x620")
        self.minsize(460, 560)
        self.configure(fg_color="#101827")

        self.grid_columnconfigure(0, weight=1)

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, padx=36, pady=(48, 18), sticky="ew")

        ctk.CTkLabel(
            header,
            text="ACADEMIC FLOW",
            font=ctk.CTkFont(family="Arial", size=27, weight="bold"),
            text_color="#FFFFFF"
        ).pack()

        ctk.CTkLabel(
            header,
            text="Sua rotina acadêmica mais organizada",
            font=ctk.CTkFont(size=13),
            text_color="#AAB7C8"
        ).pack(pady=(8, 0))

        form = ctk.CTkFrame(
            self, corner_radius=18, fg_color="#1B293B"
        )
        form.grid(row=1, column=0, padx=36, pady=18, sticky="ew")
        form.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            form,
            text="Acessar plataforma",
            font=ctk.CTkFont(size=20, weight="bold")
        ).grid(row=0, column=0, padx=26, pady=(28, 20), sticky="w")

        ctk.CTkLabel(form, text="Login ou RA").grid(
            row=1, column=0, padx=26, pady=(0, 7), sticky="w"
        )

        self.username = ctk.CTkEntry(
            form, height=44, placeholder_text="Digite seu usuário ou RA"
        )
        self.username.grid(
            row=2, column=0, padx=26, pady=(0, 18), sticky="ew"
        )

        ctk.CTkLabel(form, text="Senha").grid(
            row=3, column=0, padx=26, pady=(0, 7), sticky="w"
        )

        self.password = ctk.CTkEntry(
            form, height=44, placeholder_text="Digite sua senha", show="•"
        )
        self.password.grid(
            row=4, column=0, padx=26, pady=(0, 22), sticky="ew"
        )

        self.browser_mode = ctk.CTkCheckBox(
            form,
            text="Abrir navegador visível (recomendado nos primeiros testes)"
        )
        self.browser_mode.select()
        self.browser_mode.grid(
            row=5, column=0, padx=26, pady=(0, 22), sticky="w"
        )

        self.login_button = ctk.CTkButton(
            form,
            text="Acessar ENIAC",
            height=46,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.start_access
        )
        self.login_button.grid(
            row=6, column=0, padx=26, pady=(0, 18), sticky="ew"
        )

        self.status = ctk.CTkLabel(
            form,
            text="As credenciais não são salvas por este protótipo.",
            text_color="#AAB7C8",
            wraplength=380
        )
        self.status.grid(
            row=7, column=0, padx=26, pady=(0, 25)
        )

        ctk.CTkLabel(
            self,
            text="ACADEMIC FLOW • PROTÓTIPO INICIAL",
            text_color="#718096",
            font=ctk.CTkFont(size=10)
        ).grid(row=2, column=0, pady=(18, 24))

    def start_access(self):
        username = self.username.get().strip()
        password = self.password.get()

        if not username or not password:
            messagebox.showwarning(
                "Campos obrigatórios",
                "Preencha o login/RA e a senha para continuar."
            )
            return

        self.password.delete(0, "end")

        headless = not bool(self.browser_mode.get())

        self.login_button.configure(
            state="disabled",
            text="Abrindo navegador..."
        )
        self.status.configure(
            text="Aguarde. Estamos abrindo a plataforma ENIAC."
        )

        Thread(
            target=self.run_browser,
            args=(headless,),
            daemon=True
        ).start()

    def run_browser(self, headless):
        try:
            open_eniac(headless=headless)

            self.after(
                0,
                lambda: self.status.configure(
                    text="Sessão do navegador encerrada."
                )
            )

        except Exception as exc:
            self.after(
                0,
                lambda: messagebox.showerror(
                    "Erro ao abrir navegador", str(exc)
                )
            )

        finally:
            self.after(
                0,
                lambda: self.login_button.configure(
                    state="normal",
                    text="Acessar ENIAC"
                )
            )


