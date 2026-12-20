

    result = analyze_email_header(sample_header)

    for key, value in result.items():
        print(f"{key.upper()}: {value}")