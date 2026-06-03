from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# База данных примеров кода для разных языков
CODE_EXAMPLES = {
    "machine": {
        "name": "Машинный код / Ассемблер (x86)",
        "code": """; Ассемблер x86 (MASM/TASM синтаксис)
; Программа: сложение двух чисел (5 + 3)
; Эволюция: низкоуровневое программирование

.MODEL SMALL
.STACK 100h
.DATA
    a DB 5
    b DB 3
    sum DB ?
.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX
    
    MOV AL, a    ; загрузить 5 в AL
    ADD AL, b    ; AL = AL + 3 = 8
    MOV sum, AL  ; сохранить результат
    
    ; завершение программы
    MOV AH, 4Ch
    INT 21h
MAIN ENDP
END MAIN""",
        "description": "🔹 Машинный код и ассемблер — первый шаг эволюции. Программист управляет регистрами и памятью напрямую. Низкая абстракция, максимальная производительность."
    },
    "fortran": {
        "name": "Fortran (1957)",
        "code": """! Fortran 77/90
! Программа сложения двух чисел
! Один из первых высокоуровневых языков для научных расчётов

PROGRAM SumExample
    IMPLICIT NONE
    INTEGER :: a, b, result
    
    a = 5
    b = 3
    result = a + b
    
    PRINT *, "Sum of ", a, " and ", b, " is ", result
END PROGRAM SumExample""",
        "description": "🔹 Fortran — первый компилируемый высокоуровневый язык (1954-1957). Революция для инженеров и учёных: можно писать формулы, не думая о регистрах."
    },
    "c": {
        "name": "C (1972)",
        "code": """// Язык C — основа UNIX, системное программирование
// Компилируемый, эффективный, дал начало C++, C#, Java

#include <stdio.h>

int main() {
    int a = 5;
    int b = 3;
    int sum = a + b;
    
    printf("Sum: %d + %d = %d\\n", a, b, sum);
    return 0;
}""",
        "description": "🔹 C — мощный и гибкий. Компиляция в машинный код, ручное управление памятью. Стандарт для ОС, драйверов, встроенных систем."
    },
    "python": {
        "name": "Python (1991)",
        "code": """# Python — интерпретируемый, высокоуровневый
# Читаемый синтаксис, динамическая типизация
# Популярен в ИИ, вебе, автоматизации

def add_numbers(a, b):
    return a + b

a = 5
b = 3
result = add_numbers(a, b)
print(f"Сумма {a} + {b} = {result}")

# Простота и лаконичность — главные черты Python""",
        "description": "🔹 Python — лидер образования и Data Science. Интерпретатор выполняет построчно, быстрая разработка. Идеален для начинающих."
    },
    "go": {
        "name": "Go / Golang (2009)",
        "code": """// Go от Google: производительность + простота
// Встроенная конкурентность (горутины)
// Компилируется в статический бинарный файл

package main

import "fmt"

func main() {
    a := 5
    b := 3
    sum := a + b
    
    fmt.Printf("Сумма: %d + %d = %d\\n", a, b, sum)
}""",
        "description": "🔹 Go — современный компилируемый язык для бэкенда, облачных сервисов (Docker, Kubernetes). Быстрая компиляция, горутины."
    },
    "rust": {
        "name": "Rust (2015)",
        "code": """// Rust — безопасность памяти без сборщика мусора
// Компиляция, нулевая абстракция, borrow checker
// Один из самых любимых языков среди разработчиков

fn main() {
    let a = 5;
    let b = 3;
    let sum = a + b;
    
    println!("{} + {} = {}", a, b, sum);
}""",
        "description": "🔹 Rust — системный язык с гарантией безопасности. Используется в Firefox, криптовалютах, встраиваемых системах. Проверка заимствований на этапе компиляции."
    }
}

@app.route('/')
def index():
    """Главная страница с транслятором кода"""
    return render_template('index.html', languages=CODE_EXAMPLES)

@app.route('/get_code/<lang_key>')
def get_code(lang_key):
    """API для получения примера кода по ключу языка"""
    if lang_key in CODE_EXAMPLES:
        return jsonify({
            "success": True,
            "name": CODE_EXAMPLES[lang_key]["name"],
            "code": CODE_EXAMPLES[lang_key]["code"],
            "description": CODE_EXAMPLES[lang_key]["description"]
        })
    else:
        return jsonify({"success": False, "error": "Язык не найден"}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)