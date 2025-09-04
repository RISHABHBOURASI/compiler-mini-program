import click

@click.group()
def cli():
    """CLI Calculator"""
    pass

@click.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def add(x, y):
    click.echo(f"Result: {x + y}")

@click.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def sub(x, y):
    click.echo(f"Result: {x - y}")

@click.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def mul(x, y):
    click.echo(f"Result: {x * y}")

@click.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def div(x, y):
    if y == 0:
        click.echo("Error: Division by zero")
    else:
        click.echo(f"Result: {x / y}")

cli.add_command(add)
cli.add_command(sub)
cli.add_command(mul)
cli.add_command(div)

if __name__ == "__main__":
    cli()
