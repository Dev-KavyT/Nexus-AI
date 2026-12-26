from database.supabase_client import supabase

def test_connection():

    response = supabase.table("documents") \
        .select("*") \
        .limit(5) \
        .execute()

    print("Supabase connected successfully!")

    print(response.data)


if __name__ == "__main__":
    test_connection()