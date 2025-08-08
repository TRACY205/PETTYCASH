import openpyxl
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Expense
from datetime import datetime

def upload_expense(request):
    if request.method == 'POST' and request.FILES.get('file'):
        file = request.FILES['file']

        if not file.name.endswith('.xlsx'):
            messages.error(request, "Only Excel files (.xlsx) are supported.")
            return redirect('upload_expense')

        try:
            wb = openpyxl.load_workbook(file)
            sheet = wb.active
            uploaded_data = []

            for row in sheet.iter_rows(min_row=2, values_only=True):  # Skip header
                date_val, desc, amount = row[:3]

                # Format the date
                if isinstance(date_val, datetime):
                    date_val = date_val.date()

                if date_val and desc and amount:
                    exists = Expense.objects.filter(
                        date=date_val, description=desc, amount=amount
                    ).exists()

                    if not exists:
                        Expense.objects.create(date=date_val, description=desc, amount=amount)
                        uploaded_data.append((date_val, desc, amount))

            if uploaded_data:
                messages.success(request, f"Uploaded {len(uploaded_data)} new expense(s).")
            else:
                messages.info(request, "No new expenses were uploaded (possible duplicates).")

            return render(request, 'cashflow/upload.html', {'data': uploaded_data})

        except Exception as e:
            messages.error(request, f"Error processing file: {str(e)}")
            return redirect('upload_expense')

    return render(request, 'cashflow/upload.html')


def view_expenses(request):
    expenses = Expense.objects.all().order_by('-date')
    return render(request, 'cashflow/view_expenses.html', {'expenses': expenses})


def approve_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)
    expense.status = 'Approved'
    expense.save()
    messages.success(request, "Expense approved.")
    return redirect('view_expenses')


def reject_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)
    expense.status = 'Rejected'
    expense.save()
    messages.success(request, "Expense rejected.")
    return redirect('view_expenses')

from django.shortcuts import render

def home(request):
    return render(request, 'cashflow/home.html')
