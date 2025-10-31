from database import SessionLocal, engine, Base
from models.student import Student
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def seed_database():
    """
    Seed the database with sample student data.
    Creates 10 sample students for testing.
    """
    # Create tables
    Base.metadata.create_all(bind=engine)

    # Create database session
    db = SessionLocal()

    try:
        # Check if data already exists
        existing_count = db.query(Student).count()
        if existing_count > 0:
            logger.info(f"Database already contains {existing_count} students. Skipping seed.")
            return

        # Sample student data
        sample_students = [
            {
                "name": "John Doe",
                "age": 20,
                "group": "CS-101",
                "email": "john.doe@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=1"
            },
            {
                "name": "Jane Smith",
                "age": 22,
                "group": "CS-101",
                "email": "jane.smith@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=2"
            },
            {
                "name": "Michael Johnson",
                "age": 19,
                "group": "CS-102",
                "email": "michael.johnson@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=3"
            },
            {
                "name": "Emily Brown",
                "age": 21,
                "group": "CS-102",
                "email": "emily.brown@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=4"
            },
            {
                "name": "David Wilson",
                "age": 23,
                "group": "CS-103",
                "email": "david.wilson@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=5"
            },
            {
                "name": "Sarah Davis",
                "age": 20,
                "group": "CS-103",
                "email": "sarah.davis@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=6"
            },
            {
                "name": "James Martinez",
                "age": 22,
                "group": "CS-104",
                "email": "james.martinez@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=7"
            },
            {
                "name": "Lisa Anderson",
                "age": 19,
                "group": "CS-104",
                "email": "lisa.anderson@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=8"
            },
            {
                "name": "Robert Taylor",
                "age": 21,
                "group": "CS-105",
                "email": "robert.taylor@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=9"
            },
            {
                "name": "Amanda Thomas",
                "age": 20,
                "group": "CS-105",
                "email": "amanda.thomas@example.com",
                "avatar_url": "https://i.pravatar.cc/150?img=10"
            }
        ]

        # Create student records
        for student_data in sample_students:
            student = Student(**student_data)
            db.add(student)

        # Commit all changes
        db.commit()
        logger.info(f"Successfully seeded database with {len(sample_students)} students")

    except Exception as e:
        db.rollback()
        logger.error(f"Error seeding database: {str(e)}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    logger.info("Starting database seeding...")
    seed_database()
    logger.info("Database seeding completed!")