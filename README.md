# Education project (SQL - Understage_5)

#--Stock Market Analysys--

The task is as follows: given a ticker and a period retrive the daily
 price change from the database.


#--Requirements--
    
Python > 3.14.0
dPostgreSQL > 16


#--Installation-- (Linux)

    1) git clone https://github.com/Zakharik-Students/Understage_5.git
    2) python3 -m venv my_env
    3) source my_env/bin/activate 
    4) pip install -r requirements.txt
    5) apt install postgresql
    6) createdb stage_5 
    7) psql -h localhost -U [user] -d stage_5 -f sql/schema.sql
       # import table schema, use your username!
    8) psql -h localhost -U user -d mydb -c "\dt"
       # check import 


#--Instruction--
# will be soon

#--Contract--

-load_prices(ticker, date_from, date_to, engine) -> DataFrame
    -> return ticket, trade_date, close_price;

-add_daily_change(df) -> DataFrame 
    -> return "copy with new column"


#--Structure--

Understage_5/
    README.md, requirements.txt, .env.example, .gitignore
    sql/
        schema.sql
    src/
        __init__.py
        __main__.py
        config.py         # load_dotenv + engine
        repository.py     # request -> DataFrame
        transform.py      # comput changes (new column) 
        cli.py            # argparse + output

Interaction: config -> repository -> transform -> cli

#--Instruction--

    1) cd your/path/Understage_5/src
    2) python __main__.py [ticket] [date_from] [date_to] 
       date format: yyyy-mm-dd
