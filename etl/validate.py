from pyspark.sql.functions import col, sum


def print_dataset_info(df, dataset_name):
    """
    Print dataset name, number of rows and columns.
    """

    print(f"\n{'=' * 50}")
    print(f"{dataset_name} Dataset")
    print(f"{'=' * 50}")
    print(f"Rows: {df.count()}")
    print(f"Columns: {len(df.columns)}")


def check_null_values(df):
    """
    Display null values for each column.
    """

    print("\nChecking null values...")

    df.select([
        sum(col(column).isNull().cast("int")).alias(column)
        for column in df.columns
    ]).show()


def check_duplicate_rows(df):
    """
    Display duplicate row information.
    """

    total_rows = df.count()
    unique_rows = df.dropDuplicates().count()
    duplicate_rows = total_rows - unique_rows

    print("\nChecking duplicate rows...")
    print(f"Total rows: {total_rows}")
    print(f"Unique rows: {unique_rows}")
    print(f"Duplicate rows: {duplicate_rows}")


def print_schema(df):
    """
    Print dataframe schema.
    """

    print("\nSchema:")
    df.printSchema()


def preview_join_columns(df, columns, rows=10):

    print("\nJoin Columns Preview:")

    df.select(*columns).show(rows, truncate=False)

def show_unique_values(df, column):

    print(f"\nUnique values for {column}:")
    df.select(column).distinct().show(truncate=False)

def count_unique_values(df, column):
    total = df.select(column).distinct().count()
    print(f"Total unique {column}: {total}")