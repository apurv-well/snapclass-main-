from src.database.config import supabase
import bcrypt
import streamlit as st


class _DBErrorType:
    """Falsy sentinel returned when a database call fails."""
    def __bool__(self):
        return False


DB_ERROR = _DBErrorType()


def _is_dns_error(error_msg: str) -> bool:
    dns_markers = (
        "Name or service not known",
        "Temporary failure in name resolution",
        "getaddrinfo failed",
        "gaierror",
        "Errno -2",
        "Errno 11001",
    )
    return any(marker in error_msg for marker in dns_markers)


def _safe_db_call(operation, default=None):
    """Execute a database operation with error handling.
    
    Returns the result of the operation, or the default value if the
    database is unreachable or the Supabase client is not initialized.
    """
    if supabase is None:
        st.error("⚠️ Database is not connected. Please check your Supabase configuration.")
        return default

    try:
        return operation()
    except Exception as e:
        error_msg = str(e)
        if _is_dns_error(error_msg):
            st.error(
                "⚠️ Cannot reach the Supabase server (DNS lookup failed). "
                "Your Supabase project may be paused or deleted, or SUPABASE_URL "
                "in your Streamlit secrets may be incorrect."
            )
        elif "ConnectError" in error_msg or "ConnectionError" in error_msg:
            st.error("⚠️ Unable to connect to the database. The Supabase project may be paused or unreachable. Please check your Supabase dashboard.")
        else:
            st.error(f"⚠️ Database error: {error_msg}")
        return default


def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()

def check_pass(pwd, hashed):
    return bcrypt.checkpw(pwd.encode(), hashed.encode())


def check_teacher_exists(username):
    # Check for unique username, returns DB_ERROR if the database is unreachable
    def _query():
        response = supabase.table("teachers").select("username").eq("username", username).execute()
        return len(response.data) > 0
    result = _safe_db_call(_query, default=DB_ERROR)
    return result


def create_teacher(username, password, name):
    def _query():
        data = { "username" : username, "password": hash_pass(password), "name": name}
        response = supabase.table("teachers").insert(data).execute()
        return response.data
    return _safe_db_call(_query, default=None)


def teacher_login(username, password):
    def _query():
        response = supabase.table("teachers").select("*").eq("username", username).execute()
        if response.data:
            teacher = response.data[0]
            if check_pass(password, teacher['password']):
                return teacher
        return None
    return _safe_db_call(_query, default=DB_ERROR)


def get_all_students():
    def _query():
        response = supabase.table('students').select("*").execute()
        return response.data
    return _safe_db_call(_query, default=[])

def create_student(new_name, face_embedding=None, voice_embedding=None):
    def _query():
        data = {'name': new_name, 'face_embedding':face_embedding, "voice_embedding": voice_embedding}
        response = supabase.table('students').insert(data).execute()
        return response.data
    return _safe_db_call(_query, default=None)


def create_subject(subject_code, name, section, teacher_id):
    def _query():
        data = {"subject_code": subject_code, "name": name, "section": section, "teacher_id": teacher_id}
        response = supabase.table("subjects").insert(data).execute()
        return response.data
    return _safe_db_call(_query, default=None)

def get_teacher_subjects(teacher_id):
    def _query():
        response = supabase.table('subjects').select("*, student_subjects(count), attendance_logs(timestamp)").eq("teacher_id", teacher_id).execute()
        subjects = response.data

        for sub in subjects:
            sub['total_students'] = sub.get("student_subjects", [{}])[0].get('count', 0) if sub.get('student_subjects') else 0
            attendance = sub.get('attendance_logs', [])
            unique_sessions = len(set(log['timestamp'] for log in attendance))
            sub['total_classes'] = unique_sessions

            sub.pop('subject_student', None)
            sub.pop('attendance_logs', None)

        return subjects
    return _safe_db_call(_query, default=[])


def  enroll_student_to_subject(student_id, subject_id):
    def _query():
        data = {'student_id': student_id, "subject_id": subject_id}
        response= supabase.table('student_subjects').insert(data).execute()
        return response.data
    return _safe_db_call(_query, default=None)


def  unenroll_student_to_subject(student_id, subject_id):
    def _query():
        response= supabase.table('student_subjects').delete().eq('student_id', student_id).eq('subject_id', subject_id).execute()
        return response.data
    return _safe_db_call(_query, default=None)



def get_student_subjects(student_id):
    def _query():
        response = supabase.table('student_subjects').select('*, subjects(*)').eq('student_id', student_id).execute()
        return response.data
    return _safe_db_call(_query, default=[])


def get_student_attendance(student_id):
    def _query():
        response = supabase.table('attendance_logs').select('*, subjects(*)').eq('student_id', student_id).execute()
        return response.data
    return _safe_db_call(_query, default=[])


def create_attendance(logs):
    def _query():
        response = supabase.table('attendance_logs').insert(logs).execute()
        return response.data
    return _safe_db_call(_query, default=None)

def get_attendance_for_teacher(teacher_id):
    def _query():
        response = supabase.table('attendance_logs').select("*, subjects!inner(*)").eq('subjects.teacher_id', teacher_id).execute()
        return response.data
    return _safe_db_call(_query, default=[])

