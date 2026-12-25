import streamlit as st
from supabase import create_client, Client


def _init_supabase() -> Client | None:
    """Initialize the Supabase client with error handling."""
    try:
        url = st.secrets.get("SUPABASE_URL")
        key = st.secrets.get("SUPABASE_KEY")

        if isinstance(url, str):
            url = url.strip()
        if isinstance(key, str):
            key = key.strip()

        if not url or not key:
            st.error("⚠️ Supabase credentials are missing. Please configure SUPABASE_URL and SUPABASE_KEY in your Streamlit secrets.")
            return None

        if not url.startswith(("https://", "http://")):
            st.error("⚠️ Invalid SUPABASE_URL format. It must start with https:// (e.g. https://<project-ref>.supabase.co).")
            return None

        return create_client(url, key)
    except Exception as e:
        st.error(f"⚠️ Failed to initialize database connection: {e}")
        return None


supabase: Client | None = _init_supabase()
