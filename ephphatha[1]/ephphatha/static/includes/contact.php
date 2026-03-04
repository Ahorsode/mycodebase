<?php include 'includes/header.php'; ?>

    <section class="page-header">
        <div class="container">
            <h1>Contact Us</h1>
            <p>We'd love to hear from you</p>
        </div>
    </section>

    <section class="contact-main">
        <div class="container">
            <div class="contact-grid">
                <div class="contact-info">
                    <h2>Get In Touch</h2>
                    <div class="info-item">
                        <h3>Address</h3>
                        <p>123 Charity Way<br>City, State 12345</p>
                    </div>
                    <div class="info-item">
                        <h3>Phone</h3>
                        <p>(123) 456-7890</p>
                    </div>
                    <div class="info-item">
                        <h3>Email</h3>
                        <p>info@ephphatha.org</p>
                    </div>
                    <div class="info-item">
                        <h3>Office Hours</h3>
                        <p>Monday-Friday: 9am-5pm<br>
                        Saturday: 10am-2pm<br>
                        Sunday: Closed</p>
                    </div>
                </div>
                
                <div class="contact-form">
                    <h2>Send Us a Message</h2>
                    <form id="contactForm" method="post">
                        <div class="form-group">
                            <label for="name">Name*</label>
                            <input type="text" id="name" name="name" required>
                        </div>
                        <div class="form-group">
                            <label for="email">Email*</label>
                            <input type="email" id="email" name="email" required>
                        </div>
                        <div class="form-group">
                            <label for="phone">Phone</label>
                            <input type="tel" id="phone" name="phone">
                        </div>
                        <div class="form-group">
                            <label for="subject">Subject</label>
                            <select id="subject" name="subject">
                                <option value="general">General Inquiry</option>
                                <option value="volunteer">Volunteer Opportunity</option>
                                <option value="donation">Donation Question</option>
                                <option value="program">Program Information</option>
                                <option value="other">Other</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="message">Message*</label>
                            <textarea id="message" name="message" rows="5" required></textarea>
                        </div>
                        <button type="submit" class="btn-primary">Send Message</button>
                    </form>
                </div>
            </div>
        </div>
    </section>

    <section class="contact-map">
        <div class="container">
            <h2>Find Us</h2>
            <div class="map-container">
                <!-- Embed Google Map -->
                <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3022.215256836805!2d-73.9878446845938!3d40.748440479327925!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zNDDCsDQ0JzU0LjQiTiA3M8KwNTknMTkuNyJX!5e0!3m2!1sen!2sus!4v1620000000000!5m2!1sen!2sus" 
                width="100%" height="450" style="border:0;" allowfullscreen="" loading="lazy"></iframe>
            </div>
        </div>
    </section>

<?php include 'includes/footer.php'; ?>