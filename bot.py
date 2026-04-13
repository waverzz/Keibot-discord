import discord
from discord.ext import commands
import json
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")
PREFIX = "!"
GIF_URL = "https://i.pinimg.com/originals/f0/bc/9d/f0bc9db4e5d5d50479d513ea8636eff3.gif"

intents = discord.Intents.default()
intents.message_content= True
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# Para la base de datos
def cargar_formulas(path="formulas.json"):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

formulas = cargar_formulas()

# Comando !keiBot
@bot.command(name="keibot", aliases=["keiBot"])
async def keiBot(ctx):
    embed = discord.Embed(
        title="¡Hola! Soy KeiBot",
        description="Tu asistente de formulas matematicas :)",
        color = discord.Color.blurple()

    )
    embed.set_image(url=GIF_URL)
    embed.add_field(
        name="¿Que puedo hacer?",
        value="Usa **!info** para ver mis comandos disponibles",
        inline= False
    )
    await ctx.send(embed = embed)

# Comando !info
@bot.command()
async def info(ctx):
    embed = discord.Embed(
        title = "Lista de comandos de KeiBot",
        description = " Estos son los comandos que puedes usar:",
        color = discord.Color.blurple()
    )

# Comandos generales:
    embed.add_field(name="!KeiBot", value="Presentacion del Bot", inline=False)
    embed.add_field(name="!info", value="Muestra esta lista de comandos", inline=False)
    embed.add_field(name="!formula <tema>", value="Muestra formulas del tema que elijas", inline=False)

# Formulas de diferentes temas:
    embed.add_field(name="!derivadas", value = "Formulas de derivadas", inline=False)
    embed.add_field(name="!limites", value="Formulas de limites", inline=False)
    embed.add_field(name="!algebra", value="Formulas basicas de algebra", inline=False)
    embed.add_field(name="!trigonometria", value="Formulas trigonometricas", inline=False)
    embed.add_field(name="!areas", value="Formulas de areas geometricas", inline=False)
    embed.add_field(name="!factorizar", value="Metodos de factorizacion", inline=False)
    embed.set_footer(text="Usa cada comando para ver las formulas en imagenes")
    await ctx.send(embed=embed)

# Comando !formulas
@bot.command()
async def formula(ctx, *, tema=None):
    if tema is None:
        temas = ", ".join(formulas.keys()) or "ninguno aún"
        await ctx.send(f"📘 Escribe el tema que quieres ver. Temas disponibles: {temas}")
        return

    tema = tema.lower()
    data = formulas.get(tema)
    if not data:
        await ctx.send("⚠ No encontré ese tema en la base de datos.")
        return

    embed = discord.Embed(
        title=data.get("titulo", f"Fórmulas de {tema.capitalize()}"),
        description=data.get("descripcion", "Aquí están tus fórmulas 📄"),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !derivadas
@bot.command()
async def derivadas(ctx):
    key = "derivadas"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'derivadas' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Derivadas"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !limites
@bot.command()
async def limites(ctx):
    key = "limites"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'limites' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Límites"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !algebra
@bot.command()
async def algebra(ctx):
    key = "algebra"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'algebra' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Álgebra"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !trignometria
@bot.command()
async def trigonometria(ctx):
    key = "trigonometria"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'trigonometria' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Trigonometría"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !areas
@bot.command()
async def areas(ctx):
    key = "areas"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'areas' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Areas"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

# Comando !factorizar
@bot.command()
async def factorizar(ctx):
    key = "factorizar"
    data = formulas.get(key)
    if not data:
        await ctx.send("No hay información de 'factorizar' en la base de datos.")
        return
    embed = discord.Embed(
        title=data.get("titulo", "Factorizacion"),
        description=data.get("descripcion", ""),
        color=discord.Color.blurple()
    )
    if data.get("url"):
        embed.set_image(url=data["url"])
    await ctx.send(embed=embed)

bot.run(TOKEN)