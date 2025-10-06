import typer
from bot import SpotBot
from logger import get_logger

app = typer.Typer()
logger = get_logger()

@app.command()
def buy(symbol: str, quantity: float, dry_run: bool = True):
    """
    Place a market BUY order.
    Example: python cli.py buy BTCUSDT 0.001 --dry-run False
    """
    bot = SpotBot()
    if dry_run:
        typer.echo(f"[DRY-RUN] Would buy {quantity} of {symbol}")
        return
    try:
        res = bot.market_order(symbol, "BUY", quantity)
        typer.echo(f"Order ID: {res['orderId']}, Status: {res['status']}")
    except Exception as e:
        typer.echo(f"Error: {e}")

@app.command()
def sell(symbol: str, quantity: float, dry_run: bool = True):
    """
    Place a market SELL order.
    Example: python cli.py sell BTCUSDT 0.001 --dry-run False
    """
    bot = SpotBot()
    if dry_run:
        typer.echo(f"[DRY-RUN] Would sell {quantity} of {symbol}")
        return
    try:
        res = bot.market_order(symbol, "SELL", quantity)
        typer.echo(f"Order ID: {res['orderId']}, Status: {res['status']}")
    except Exception as e:
        typer.echo(f"Error: {e}")

if __name__ == "__main__":
    app()