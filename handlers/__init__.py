from .start import register_start
from .help import register_help
from .admin import register_admin
from .stats import register_stats
from .feedback import register_feedback
from .image import register_image, register_image_button
from .premium import register_premium
from .referral import register_referral
from .text import register_text

def register_all(bot):
    register_start(bot)
    register_help(bot)
    register_admin(bot)
    register_stats(bot)
    register_feedback(bot)
    register_image(bot)
    register_image_button(bot)
    register_premium(bot)
    register_referral(bot)
    register_text(bot)   # ВСЕГДА последним!
