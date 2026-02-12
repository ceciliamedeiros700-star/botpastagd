# -*- coding: utf-8 -*-
"""
Created on Wed Feb 11 17:00:35 2026

@author: CeciliaCosta
"""

import os
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")

async def salvar_imagem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        # Pega a maior qualidade da foto enviada
        foto = update.message.photo[-1]
        arquivo = await foto.get_file()

        # Data atual
        data_hoje = datetime.now().strftime("%d-%m-%Y")

        # Criar pasta com a data
        base_path = r"C:\Users\CeciliaCosta\OneDrive - Simm\Imagens\FOTOS BOT"
        pasta = os.path.join(base_path, data_hoje)

        os.makedirs(pasta, exist_ok=True)

        # Nome do arquivo
        nome_arquivo = f"{datetime.now().strftime('%H%M%S')}.jpg"
        caminho = os.path.join(pasta, nome_arquivo)

        # Download
        await arquivo.download_to_drive(caminho)

        await update.message.reply_text(f"Imagem salva em {pasta}")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.PHOTO, salvar_imagem))

print("Bot rodando...")
app.run_polling()
