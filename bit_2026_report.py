import pandas as pd

def get_totals(filename, transaction_type='Debit'):
    df = pd.read_csv(filename)
    filtered = df[df[' Credit/Debit'] == f' {transaction_type}']
    return filtered.groupby(' From/To')[' Amount'].sum()

if __name__ == '__main__':
    totals = get_totals('bit_transactions_2026.csv', 'Debit')

    print(totals.sort_values(ascending=False).head(1))