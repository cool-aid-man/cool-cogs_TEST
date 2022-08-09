from typing import Literal
import asyncio
import discord
from amari import AmariClient
from redbot.core import commands
from redbot.core.bot import Red
from redbot.core.utils.predicates import ReactionPredicate
from redbot.core.utils.menus import start_adding_reactions
from redbot.core.config import Config

RequestType = Literal["discord_deleted_user", "owner", "user", "user_strict"]

EMOJI = "<:SS_dot:964785257746423838>"

class AmariShop(commands.Cog):
    """
    buy roles using amari levels
    """

    def __init__(self, bot: Red) -> None:
        self.bot = bot
        self.config = Config.get_conf(
            self,
            identifier=923470,
            force_registration=True,
        )
        default_guild = {
            "roles": {
                "one": {"level": 10, "role": None, "perks": ["Not set"]},
                "two": {"level": 20, "role": None, "perks": ["Not set"]},
                "three": {"level": 30, "role": None, "perks": ["Not set"]},
                "four": {"level": 40, "role": None, "perks": ["Not set"]},
                "five": {"level": 50, "role": None, "perks": ["Not set"]},
                "six": {"level": 60, "role": None, "perks": ["Not set"]},
                "seven": {"level": 70, "role": None, "perks": ["Not set"]},
                "eight": {"level": 80, "role": None, "perks": ["Not set"]},
                "nine": {"level": 90, "role": None, "perks": ["Not set"]},
                "ten": {"level": 100, "role": None, "perks": ["Not set"]},
            },
            "pingrole": None
        }
        self.config.register_guild(**default_guild)
        self.amari = AmariClient("ca044a8e8235eec1be3918df.8963c1.a012a930dc059a2f76445e00bea")

    async def red_delete_data_for_user(self, *, requester: RequestType, user_id: int) -> None:
        # TODO: Replace this with the proper end user data removal handling.
        super().red_delete_data_for_user(requester=requester, user_id=user_id)

    async def get_amari_level(self, member: discord.Member) -> int:
        level = await self.amari.fetch_user(member.guild.id, member.id)
        if level is None:
            return 0
        return level.level

    async def can_buy(self, ctx, rank: str, current_level: int) -> bool:
        rank = await self.config.guild(ctx.guild).roles.get_raw(rank, "level")
        return int(rank) <= current_level

    async def has_previous_role(self, member: discord.Member, rank: int) -> bool:
        if rank == 1:
            return True
        rank1 = await self.num_to_str(rank-1)
        role = await self.config.guild(member.guild).roles.get_raw(rank1, "role")
        return any(r.id == role for r in member.roles)

    async def get_role(self, ctx, rank: str) -> discord.Role:
        conf = await self.config.guild(ctx.guild).roles.all()
        return ctx.guild.get_role(conf[rank]["role"])

    async def num_to_str(self, number: int) -> str:
        return "one" if number == 1 else "two" if number == 2 else "three" if number == 3 else "four" if number == 4 else "five" if number == 5 else "six" if number == 6 else "seven" if number == 7 else "eight" if number == 8 else "nine" if number == 9 else "ten"

    async def str_to_num(self, string: str) -> int:
        return 1 if string == "one" else 2 if string == "two" else 3 if string == "three" else 4 if string == "four" else 5 if string == "five" else 6 if string == "six" else 7 if string == "seven" else 8 if string == "eight" else 9 if string == "nine" else 10

    async def get_user_rank(self, member: discord.Member) -> int:
        conf = await self.config.guild(member.guild).roles.all()
        for roles in member.roles:
            try:
                if conf["one"]["role"] == roles.id:
                    return 1
                if conf["two"]["role"] == roles.id:
                    return 2
                if conf["three"]["role"] == roles.id:
                    return 3
                if conf["four"]["role"] == roles.id:
                    return 4
                if conf["five"]["role"] == roles.id:
                    return 5
                if conf["six"]["role"] == roles.id:
                    return 6
                if conf["seven"]["role"] == roles.id:
                    return 7
                if conf["eight"]["role"] == roles.id:
                    return 8
                if conf["nine"]["role"] == roles.id:
                    return 9
                if conf["ten"]["role"] == roles.id:
                    return 10
            except KeyError:
                continue

    async def req_message(self, required: int, current: int) -> str:
        if required > current:
            return f":x: You need `{str(required - current)}` more levels to buy this role."
        else:
            return f":white_check_mark: Reducing `{required}` from `{current}`, will leave you with `{current - required}` levels."

    async def gen_success_embed(self, new_level: int, user: discord.Member, role: discord.Role) -> discord.Embed:
        em = discord.Embed(
            title=":white_check_mark: Purchase Successful",
        )
        em.description = f"{user.mention} has purchased the {role.name} role."
        em.add_field(name=f"{EMOJI} Copy Paste", value=f"```*gl {user.mention} {new_level}```")
        return em

    @commands.group()
    @commands.guild_only()
    @commands.admin()
    async def shopset(self, ctx: commands.Context):
        """
        set shop settings
        """

    @shopset.command()
    async def role(self, ctx: commands.Context, rank:str, role: discord.Role = None):
        """set role to buy"""
        if rank.lower() not in ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]:
            return await ctx.send("Invalid rank. Must be one of: one, two, three, four, five, six, seven, eight, nine, ten")
        if role is None:
            return await self.config.guild(ctx.guild).roles.set_raw(rank, "role", value=None)
        await self.config.guild(ctx.guild).roles.set_raw(rank, "role", value=role.id)
        await ctx.send("Role set")

    @shopset.command()
    async def level(self, ctx: commands.Context, rank: str, level: int):
        """set level to buy"""
        if rank.lower() not in ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]:
            return await ctx.send("Invalid rank. Must be one of: one, two, three, four, five, six, seven, eight, nine, ten")
        await self.config.guild(ctx.guild).roles.set_raw(rank, "level", value=level)
        await ctx.send("Level set")

    @shopset.command()
    async def perks(self, ctx: commands.Context, rank: str, *perks: str):
        if rank.lower() not in ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]:
            return await ctx.send("Invalid rank. Must be one of: one, two, three, four, five, six, seven, eight, nine, ten")
        await self.config.guild(ctx.guild).roles.set_raw(rank, "perks", value=perks)
        await ctx.send("Perks set")

    @shopset.command()
    async def ping(self, ctx: commands.Context, role: discord.Role):
        """set the mod role to ping"""
        await self.config.guild(ctx.guild).pingrole.set(role.id)
        await ctx.send("Ping role set")

    @shopset.command()
    async def settings(self, ctx: commands.Context):
        """show all the settings"""
        conf = await self.config.guild(ctx.guild).all()
        embed = discord.Embed(title="Amari Shop Settings")
        embed.add_field(name="Ping Role", value=ctx.guild.get_role(conf["pingrole"]).mention if conf["pingrole"] is not None else "None")
        for rank in conf["roles"]:
            role = ctx.guild.get_role(conf["roles"][rank]["role"])
            if role is None:
                continue
            perk = "\n".join(conf["roles"][rank]["perks"])
            embed.add_field(name=f"{rank} - {role.name}", value=f"Level: {conf['roles'][rank]['level']}\nPerks: {perk}", inline=False)
        await ctx.send(embed=embed)

    @commands.command()
    @commands.guild_only()
    async def testshop(self, ctx: commands.Context, rank: int):
        """Display the Amari Shop"""
        if rank not in [1,2,3,4,5,6,7,8,9,10]:
            e = discord.Embed(title="Amari Shop", description="Invalid rank. Must be one of: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10", color=discord.Color.red())
            return await ctx.send(embed=e)
        user_level = await self.get_amari_level(ctx.author)
        conf = await self.config.guild(ctx.guild).roles.all()
        rank_str = await self.num_to_str(rank)
        role = ctx.guild.get_role(conf[rank_str]["role"])
        req_level = conf[rank_str]["level"]
        can_buy = await self.can_buy(ctx, rank_str, user_level)
        has_prev_role = await self.has_previous_role(ctx.author, rank)
        if role is None:
            return await ctx.send("Shop is not set up for that rank currently.")
        em = discord.Embed(title="Amari Shop")
        em.add_field(name=f"{EMOJI} Role", value=f"{role.mention}", inline=False)
        em.add_field(name=f"{EMOJI} Calculation", value=await self.req_message(req_level, user_level), inline = False)
        if has_prev_role:
            em.add_field(name=f"{EMOJI} Required Role", value=f":white_check_mark: {ctx.guild.get_role(conf[await self.num_to_str(rank-1)]['role']).mention}") if rank > 1 else ":white_check_mark: none"
        else:
            em.add_field(name=f"{EMOJI} Required Role", value=f":x: {ctx.guild.get_role(conf[await self.num_to_str(rank-1)]['role']).mention}") if rank > 1 else ":x: none"
        em.add_field(name=f"{EMOJI} Has Enough Levels", value=":white_check_mark: Yes" if can_buy else ":x: No", inline=False)
        if not can_buy and has_prev_role:
            em.set_footer(text="You can purchase once you gain all requirements.")
        else:
            em.set_footer(text="React with ✅ to purchase.")
        perks = conf[rank_str]["perks"]
        perks = "\n ".join(perks)
        em.add_field(name=f"{EMOJI} Perks", value=perks, inline=False)
        msg = await ctx.send(embed=em)
        if can_buy and has_prev_role:
            start_adding_reactions(msg, ["✅"])
            pred = ReactionPredicate.with_emojis(["✅"], message=msg, user=ctx.author)
            try:
                await ctx.bot.wait_for("reaction_add", check=pred, timeout=120)
                if pred:
                    em = await self.gen_success_embed(user_level-req_level, ctx.author, role)
                    await ctx.author.add_roles(role, reason="Amari Shop")
                    if await self.config.guild(ctx.guild).pingrole():
                        pingrole = await self.config.guild(ctx.guild).pingrole()
                        pingrole = ctx.guild.get_role(pingrole)
                        await ctx.send(embed=em, content=pingrole.mention, allowed_mentions=discord.AllowedMentions(users=True, roles=True, everyone=False))
                    else:
                        await ctx.send(embed=em)
            except asyncio.TimeoutError:
                await msg.clear_reactions()

    @commands.is_owner()
    @commands.command()
    async def test(self, ctx: commands.Context):
        """test"""
        rank  = await self.get_user_rank(ctx.author)
        rank = await self.num_to_str(rank)
        rank = await self.get_role(ctx, str(rank))
        await ctx.send(rank)
        await ctx.send(await self.config.guild(ctx.guild).roles.all())
