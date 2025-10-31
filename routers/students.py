from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
import logging

from database import get_db
from models.student import Student
from schemas.student import StudentCreate, StudentUpdate, StudentResponse, ErrorResponse

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get(
    "/students",
    response_model=List[StudentResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all students",
    description="Retrieve a list of all students in the directory"
)
def get_all_students(db: Session = Depends(get_db)):
    """
    Retrieve all students from the database.

    Returns:
        List of all student records
    """
    try:
        students = db.query(Student).all()
        return students
    except Exception as e:
        logger.error(f"Error fetching students: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching students"
        )


@router.get(
    "/students/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
    summary="Get student by ID",
    description="Retrieve a single student record by their ID",
    responses={404: {"model": ErrorResponse}}
)
def get_student(student_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific student by ID.

    Args:
        student_id: The ID of the student to retrieve

    Returns:
        Student record if found

    Raises:
        HTTPException: 404 if student not found
    """
    try:
        student = db.query(Student).filter(Student.id == student_id).first()

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )

        return student
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching student {student_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching the student"
        )


@router.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create new student",
    description="Create a new student record",
    responses={400: {"model": ErrorResponse}}
)
def create_student(student_data: StudentCreate, db: Session = Depends(get_db)):
    """
    Create a new student record.

    Args:
        student_data: Student information to create

    Returns:
        Created student record with ID

    Raises:
        HTTPException: 400 if validation fails or email already exists
    """
    try:
        # Create new student instance
        new_student = Student(
            name=student_data.name,
            age=student_data.age,
            group=student_data.group,
            email=student_data.email,
            avatar_url=student_data.avatar_url
        )

        # Add to database
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        logger.info(f"Created new student: {new_student.id} - {new_student.name}")
        return new_student

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Student with email {student_data.email} already exists"
        )
    except Exception as e:
        db.rollback()
        logger.error(f"Error creating student: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while creating the student"
        )


@router.put(
    "/students/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
    summary="Update student",
    description="Update an existing student record",
    responses={
        400: {"model": ErrorResponse},
        404: {"model": ErrorResponse}
    }
)
def update_student(
        student_id: int,
        student_data: StudentUpdate,
        db: Session = Depends(get_db)
):
    """
    Update an existing student record.

    Args:
        student_id: ID of the student to update
        student_data: Updated student information

    Returns:
        Updated student record

    Raises:
        HTTPException: 404 if student not found, 400 if validation fails
    """
    try:
        # Find existing student
        student = db.query(Student).filter(Student.id == student_id).first()

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )

        # Update fields
        student.name = student_data.name
        student.age = student_data.age
        student.group = student_data.group
        student.email = student_data.email
        student.avatar_url = student_data.avatar_url

        # Commit changes
        db.commit()
        db.refresh(student)

        logger.info(f"Updated student: {student.id} - {student.name}")
        return student

    except HTTPException:
        raise
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Student with email {student_data.email} already exists"
        )
    except Exception as e:
        db.rollback()
        logger.error(f"Error updating student {student_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while updating the student"
        )


@router.delete(
    "/students/{student_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete student",
    description="Delete a student record by ID",
    responses={404: {"model": ErrorResponse}}
)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    """
    Delete a student record.

    Args:
        student_id: ID of the student to delete

    Returns:
        Success message

    Raises:
        HTTPException: 404 if student not found
    """
    try:
        # Find student
        student = db.query(Student).filter(Student.id == student_id).first()

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )

        # Delete student
        student_name = student.name
        db.delete(student)
        db.commit()

        logger.info(f"Deleted student: {student_id} - {student_name}")
        return {
            "message": f"Student {student_name} (ID: {student_id}) successfully deleted"
        }

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error deleting student {student_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while deleting the student"
        )