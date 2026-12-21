import os
import random
import discord
from model import get_class
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptımmm!')

@bot.command()
async def hello(ctx):
    await ctx.send(f"Merhaba! Ben {bot.user}, Rojda'nın Discord sohbet botuyummm!")

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def multiply(ctx, left: int, right: int):
    """Multiplies two numbers together."""
    await ctx.send(left * right)

@bot.group()
async def cool(ctx):
    """Says if a user is cool.
    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')

@cool.command(name='bot1')
async def _bot1(ctx):
    """Is the bot1 cool?"""
    await ctx.send('Yes, the bot1 is cool.')

@cool.command(name='bot')
async def _bot(ctx):
    """Is the botcool?"""
    await ctx.send('Yes, the bot is cool.')

@cool.command(name='rojda')
async def _rojda(ctx):
    """Is Rojda cool?"""
    await ctx.send('Yes, Rojda is cool.')

@cool.command(name='zümra')
async def _zümra(ctx):
    """Is Zümra cool?"""
    await ctx.send('Yes, Zümra is cool.')

@bot.command()
async def bye(ctx):
    await ctx.send(f'Hoşça kal! Ben {bot.user}, Görüşürüz!')

@bot.command()
async def mem(ctx):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    images_dir = os.path.join(base_dir, 'images')
    img_list = os.listdir(images_dir)
    img_name = random.choice(img_list) 
    img_path = os.path.join(images_dir, img_name)
    with open(img_path, 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''duck komutunu çağırdığımızda, program ordek_resmi_urlsi_al fonksiyonunu çağırır.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Görselin kaydedildi ./{attachment.filename}")
            label, confidence = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=file_name)
            confidence_percent = round(confidence * 100)
            await ctx.send(f"Bence bu fotoğraf {confidence_percent}% {label}")
    else:
       await ctx.send("Görsel yüklemedin :(")



bot.run("MTUyNjI4OTc3NzE5NDY5NjgxNg.GmAb7r.VhcFZEm9peTvzST_T4jkJDtSIOiY4SUpvJry5M")