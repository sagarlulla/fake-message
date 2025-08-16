import { Component } from 'react';
import { Container, Row, Form, Button } from 'react-bootstrap';
import '../node_modules/bootstrap/dist/css/bootstrap.min.css';
import Axios from 'axios';


export default class FakeMssgDetection extends Component {
        constructor(props) {
                super(props);
                this.state = { sentence: '', probability: '', hidden: true };
        }
        handleChangeSentence = (event) => {
                event.preventDefault();
                this.setState({ sentence: event.target.value });
        }
        handleSubmitButton = (event) => {
                event.preventDefault();
                Axios.post('http://127.0.0.1:8000/sentence', {
                        sent: this.state.sentence
                }).then(response => this.setState({ probability: `${response.data}%`, hidden: false }));
        }

        render() {

                return (
                        <Container className="justify-content-center">
                                <Form onSubmit={this.handleSubmitButton}>
                                        <Form.Group>
                                                <Row className="justify-content-center">
                                                        <Form.Control className="emailInputsize form-control" size="lg" type="text" placeholder="Enter text....." value={this.state.sentence} onChange={this.handleChangeSentence} disabled={this.state.showDetails} required></Form.Control>
                                                        <Button type="submit" size="lg">Submit</Button>
                                                </Row>
                                                <Row className="justify-content-center">
                                                        <p hidden={this.state.hidden}>{this.state.probability} probability that this news is true.</p>
                                                </Row>
                                        </Form.Group>
                                </Form>
                        </Container>
                )
        }
}
